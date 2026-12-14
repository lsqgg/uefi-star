#!/usr/bin/env python3
"""Extract Mu-Silicium Binaries/star (QcomPkg/Drivers/*.{efi,depex,inf} + RawFiles/*) from Xiaomi 11 Ultra xbl.img."""
import struct
import sys
import uuid
import zlib
from pathlib import Path

DRIVER_MAP = {
    "EnvDxe": ("EnvDxe", "EnvDxe"),
    "ShmBridgeDxeLA": ("ShmBridgeDxe", "ShmBridgeDxeLA"),
    "ScmDxeLA": ("TzDxe", "ScmDxeLA"),
    "TzDxeLA": ("TzDxe", "TzDxeLA"),
    "ChipInfo": ("ChipInfoDxe", "ChipInfoDxe"),
    "PlatformInfoDxeDriver": ("PlatformInfoDxe", "PlatformInfoDxe"),
    "ProjectInfoDxeDriver": ("ProjectInfoDxe", "ProjectInfoDxe"),
    "DALSys": ("DALSYSDxe", "DALSYSDxe"),
    "HALIOMMU": ("HALIOMMUDxe", "HALIOMMUDxe"),
    "HWIODxeDriver": ("HWIODxe", "HWIODxe"),
    "UFSDxe": ("UFSDxe", "UFSDxe"),
    "CmdDbDxe": ("CmdDbDxe", "CmdDbDxe"),
    "PwrUtilsDxe": ("PwrUtilsDxe", "PwrUtilsDxe"),
    "RpmhDxe": ("RpmhDxe", "RpmhDxe"),
    "NpaDxe": ("NpaDxe", "NpaDxe"),
    "ULogDxe": ("ULogDxe", "ULogDxe"),
    "VcsDxe": ("VcsDxe", "VcsDxe"),
    "ClockDxe": ("ClockDxe", "ClockDxe"),
    "ICBDxe": ("ICBDxe", "ICBDxe"),
    "SmemDxe": ("SmemDxe", "SmemDxe"),
    "CPRDxe": ("CPRDxe", "CPRDxe"),
    "GpiDxe": ("GpiDxe", "GpiDxe"),
    "I2C": ("I2CDxe", "I2CDxe"),
    "SPI": ("SPIDxe", "SPIDxe"),
    "SPMI": ("SPMIDxe", "SPMIDxe"),
    "PmicDxe": ("PmicDxe", "PmicDxeLa"),
    "SdccDxe": ("SdccDxe", "SdccDxe"),
    "DALTLMM": ("TLMMDxe", "TLMMDxe"),
    "FeatureEnablerDxe": ("FeatureEnablerDxe", "FeatureEnablerDxe"),
    "DisplayDxe": ("DisplayDxe", "DisplayDxe"),
    "ButtonsDxe": ("ButtonsDxe", "ButtonsDxe"),
    "ChargerExDxe": ("ChargerExDxe", "ChargerExDxe"),
    "IPCCDxe": ("IPCCDxe", "IPCCDxe"),
    "GlinkDxe": ("GLinkDxe", "GLinkDxe"),
    "PmicGlinkDxe": ("PmicGlinkDxe", "PmicGlinkDxe"),
    "QcomChargerDxeLA": ("QcomChargerDxe", "QcomChargerDxeLA"),
    "UsbPwrCtrlDxe": ("UsbPwrCtrlDxe", "UsbPwrCtrlDxe"),
    "TsensDxe": ("TsensDxe", "TsensDxe"),
    "DDRInfoDxe": ("DDRInfoDxe", "DDRInfoDxe"),
    "UsbfnDwc3Dxe": ("UsbfnDwc3Dxe", "UsbfnDwc3Dxe"),
    "XhciPciEmulation": ("XhciPciEmulationDxe", "XhciPciEmulationDxe"),
    "XhciDxe": ("XhciDxe", "XhciDxe"),
    "UsbMsdDxe": ("UsbMsdDxe", "UsbMsdDxe"),
    "UsbDeviceDxe": ("UsbDeviceDxe", "UsbDeviceDxe"),
    "UsbConfigDxe": ("UsbConfigDxe", "UsbConfigDxe"),
    "UsbInitDxe": ("UsbInitDxe", "UsbInitDxe"),
    "UCDxe": ("UCDxe", "UCDxe"),
    "RngDxe": ("RNGDxe", "RngDxe"),
    "PILDxe": ("PILDxe", "PILDxe"),
    "PILProxyDxe": ("PILProxyDxe", "PILProxyDxe"),
    "SPSSDxe": ("SPSSDxe", "SPSSDxe"),
}

GZIP_GUID = "1D301FE9-BE79-4353-91C2-D23BC959AE0C"


def iter_ffs(buf: bytes):
    idx = 0
    while True:
        pos = buf.find(b"_FVH", idx)
        if pos == -1:
            break
        base = pos - 0x28
        if base < 0:
            idx = pos + 4
            continue
        fv_len = struct.unpack_from("<Q", buf, base + 0x20)[0]
        hdr_len = struct.unpack_from("<H", buf, base + 0x30)[0]
        ext_off = struct.unpack_from("<H", buf, base + 0x34)[0]
        fpos = base + ((ext_off + struct.unpack_from("<I", buf, base + ext_off + 16)[0] + 7) & ~7) if ext_off else base + ((hdr_len + 7) & ~7)
        end = min(len(buf), base + fv_len)
        while fpos + 24 <= end:
            hdr = buf[fpos:fpos + 24]
            if hdr == b"\xff" * 24 or hdr == b"\x00" * 24:
                break
            guid = str(uuid.UUID(bytes_le=hdr[0:16])).upper()
            ftype = hdr[18]
            attrs = hdr[19]
            size = hdr[20] | (hdr[21] << 8) | (hdr[22] << 16)
            hdr_size = 24
            if attrs & 0x01:
                size = struct.unpack_from("<Q", buf, fpos + 24)[0]
                hdr_size = 32
            if size < hdr_size or fpos + size > end:
                break
            body = buf[fpos + hdr_size:fpos + size]
            fpos = (fpos + size + 7) & ~7
            if ftype == 0xF0:
                continue
            yield ftype, guid, body
        idx = pos + 4


def parse_sections(body: bytes):
    spos = 0
    ui = None
    pe32 = None
    depex = None
    raw = None
    guided = []
    while spos + 4 <= len(body):
        ssize = body[spos] | (body[spos + 1] << 8) | (body[spos + 2] << 16)
        stype = body[spos + 3]
        shdr = 4
        if ssize == 0xFFFFFF:
            ssize = struct.unpack_from("<I", body, spos + 4)[0]
            shdr = 8
        if ssize < shdr or spos + ssize > len(body):
            break
        sdata = body[spos + shdr:spos + ssize]
        spos = (spos + ssize + 3) & ~3
        if stype == 0x15:
            ui = sdata.decode("utf-16-le", errors="ignore").rstrip("\x00")
        elif stype == 0x10:
            pe32 = sdata
        elif stype == 0x13:
            depex = sdata
        elif stype == 0x19:
            raw = sdata
        elif stype == 0x02:
            sguid = str(uuid.UUID(bytes_le=sdata[0:16])).upper()
            doff = struct.unpack_from("<H", sdata, 16)[0] - shdr
            guided.append((sguid, sdata[doff:]))
    return ui, pe32, depex, raw, guided


def main():
    if len(sys.argv) != 3:
        raise SystemExit(f"Usage: {sys.argv[0]} <xbl.img> <out_binaries_star_dir>")
    xbl_path = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    drivers_dir = out_dir / "QcomPkg" / "Drivers"
    raw_dir = out_dir / "RawFiles"
    drivers_dir.mkdir(parents=True, exist_ok=True)
    raw_dir.mkdir(parents=True, exist_ok=True)

    xbl = xbl_path.read_bytes()
    buffers = [xbl]
    for ftype, guid, body in iter_ffs(xbl):
        if ftype == 0x0B:
            _, _, _, _, guided = parse_sections(body)
            for sguid, payload in guided:
                if sguid == GZIP_GUID:
                    buffers.append(zlib.decompressobj(16 + zlib.MAX_WBITS).decompress(payload))

    extracted_drivers = set()
    extracted_raw = set()
    for buf in buffers:
        for ftype, guid, body in iter_ffs(buf):
            if ftype == 0x01:
                continue
            ui, pe32, depex, raw, _ = parse_sections(body)
            if not ui:
                continue
            if ftype == 0x07 and ui in DRIVER_MAP and pe32:
                folder, base = DRIVER_MAP[ui]
                ddir = drivers_dir / folder
                ddir.mkdir(parents=True, exist_ok=True)
                (ddir / f"{base}.efi").write_bytes(pe32)
                bin_lines = []
                if depex:
                    (ddir / f"{base}.depex").write_bytes(depex)
                    bin_lines.append(f"  DXE_DEPEX|{base}.depex|*")
                bin_lines.append(f"  PE32|{base}.efi|*")
                inf_text = (
                    "[Defines]\n"
                    "  INF_VERSION                    = 0x0001001B\n"
                    f"  BASE_NAME                      = {base}\n"
                    f"  FILE_GUID                      = {guid}\n"
                    "  MODULE_TYPE                    = DXE_DRIVER\n"
                    "  VERSION_STRING                 = 1.0\n"
                    "  ENTRY_POINT                    = EfiEntry\n\n"
                    "[Binaries.AARCH64]\n"
                    + "\n".join(bin_lines)
                    + "\n\n[Depex]\n  TRUE\n"
                )
                (ddir / f"{base}.inf").write_text(inf_text)
                extracted_drivers.add(ui)
            elif ftype == 0x02 and raw is not None:
                (raw_dir / ui).write_bytes(raw)
                extracted_raw.add(ui)

    missing = sorted(set(DRIVER_MAP.keys()) - extracted_drivers)
    print(f"Extracted {len(extracted_drivers)}/{len(DRIVER_MAP)} DXE drivers, {len(extracted_raw)} RawFiles -> {out_dir}")
    if missing:
        raise SystemExit(f"Missing expected drivers: {missing}")


if __name__ == "__main__":
    main()
