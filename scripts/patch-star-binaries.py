#!/usr/bin/env python3
"""Apply standard Project-Silicium Lahaina (SM8350) DXE patches to Xiaomi 11 Ultra (star) binaries.

Verified byte-for-byte against Project-Silicium/Device-Binaries (venus / vili Lahaina BOOT.MXF.1.0):
  1. ClockDxe:     NOP DCD dependency disable call so MDSS display stays alive during UEFI boot.
  2. TzDxeLA:      Set global TZ applet flag FALSE -> TRUE to prevent boot crash.
  3. ButtonsDxe:   Remap Qcom power key code 0x102 -> Enter (0x0D) for UEFI menu navigation.
  4. PmicDxeLa:    Bypass LPM/host-mode callback issue (same as venus).
  5. UsbConfigDxe: Skip USB deinit / IOMMU detach in ExitBootServices so OS keeps USB working.
  6. UsbMsdDxe:    Mark storage non-removable.
"""
import sys
from pathlib import Path

PATCHES = [
    (
        "ClockDxe", "ClockDxe",
        [(0x00BB4C, bytes.fromhex("03eaff97"), bytes.fromhex("1f2003d5"))],
    ),
    (
        "TzDxe", "TzDxeLA",
        [(0x00D46C, bytes.fromhex("00"), bytes.fromhex("01"))],
    ),
    (
        "ButtonsDxe", "ButtonsDxe",
        [
            (0x0039DC, bytes.fromhex("4820"), bytes.fromhex("a801")),
            (0x0039E0, bytes.fromhex("e4"),   bytes.fromhex("f7")),
        ],
    ),
    (
        "PmicDxe", "PmicDxeLa",
        [
            (0x013870, bytes.fromhex("4802"), bytes.fromhex("1200")),
            (0x013873, bytes.fromhex("34"),   bytes.fromhex("14")),
        ],
    ),
    (
        "UsbConfigDxe", "UsbConfigDxe",
        [
            (0x004A80, bytes.fromhex("8901"), bytes.fromhex("0c00")),
            (0x004A83, bytes.fromhex("34"),   bytes.fromhex("14")),
            (0x004ABC, bytes.fromhex("8901"), bytes.fromhex("0c00")),
            (0x004ABF, bytes.fromhex("34"),   bytes.fromhex("14")),
        ],
    ),
    (
        "UsbMsdDxe", "UsbMsdDxe",
        [(0x003B19, bytes.fromhex("10"), bytes.fromhex("00"))],
    ),
]


def apply_all(binaries_star_dir: Path) -> None:
    drivers = binaries_star_dir / "QcomPkg" / "Drivers"
    for folder, name, hunks in PATCHES:
        ddir = drivers / folder
        src = ddir / f"{name}.efi"
        dst = ddir / f"{name}.patched.efi"
        inf = ddir / f"{name}.inf"
        data = bytearray(src.read_bytes())
        for off, expected, replacement in hunks:
            actual = bytes(data[off:off + len(expected)])
            if actual != expected:
                raise RuntimeError(
                    f"{folder}/{name}.efi @ 0x{off:x}: expected {expected.hex()}, got {actual.hex()}"
                )
            data[off:off + len(expected)] = replacement
        dst.write_bytes(data)
        inf_text = inf.read_text()
        old_line = f"PE32|{name}.efi|*"
        new_line = f"PE32|{name}.patched.efi|*"
        if old_line in inf_text:
            inf.write_text(inf_text.replace(old_line, new_line))
        elif new_line not in inf_text:
            raise RuntimeError(f"Could not update {inf}")
        print(f"Patched {folder}/{name}.patched.efi ({len(hunks)} hunks)")


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("Binaries/star")
    apply_all(target)
