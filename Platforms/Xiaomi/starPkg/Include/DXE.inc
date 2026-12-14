  INF MdeModulePkg/Core/Dxe/DxeMain.inf
  INF MdeModulePkg/Universal/PCD/Dxe/Pcd.inf

  INF Binaries/star/QcomPkg/Drivers/EnvDxe/EnvDxe.inf

  INF MdeModulePkg/Universal/ReportStatusCodeRouter/RuntimeDxe/ReportStatusCodeRouterRuntimeDxe.inf
  INF MdeModulePkg/Universal/StatusCodeHandler/RuntimeDxe/StatusCodeHandlerRuntimeDxe.inf
  INF ArmPkg/Drivers/CpuDxe/CpuDxe.inf
  INF MdeModulePkg/Core/RuntimeDxe/RuntimeDxe.inf
  INF MdeModulePkg/Universal/SecurityStubDxe/SecurityStubDxe.inf

  INF Binaries/star/QcomPkg/Drivers/ShmBridgeDxe/ShmBridgeDxeLA.inf
  INF Binaries/star/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf
  INF Binaries/star/QcomPkg/Drivers/TzDxe/TzDxeLA.inf

  INF MdeModulePkg/Universal/WatchdogTimerDxe/WatchdogTimer.inf
  INF MdeModulePkg/Universal/CapsuleRuntimeDxe/CapsuleRuntimeDxe.inf
  INF MdeModulePkg/Universal/Variable/RuntimeDxe/VariableRuntimeDxe.inf
  INF EmbeddedPkg/EmbeddedMonotonicCounter/EmbeddedMonotonicCounter.inf
  INF MdeModulePkg/Universal/ResetSystemRuntimeDxe/ResetSystemRuntimeDxe.inf
  INF EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf
  INF EmbeddedPkg/MetronomeDxe/MetronomeDxe.inf
  INF MdeModulePkg/Universal/HiiDatabaseDxe/HiiDatabaseDxe.inf
  INF ArmPkg/Drivers/ArmGicDxe/ArmGicDxe.inf
  INF ArmPkg/Drivers/TimerDxe/TimerDxe.inf

  INF Binaries/star/QcomPkg/Drivers/ChipInfoDxe/ChipInfoDxe.inf
  INF Binaries/star/QcomPkg/Drivers/PlatformInfoDxe/PlatformInfoDxe.inf
  INF Binaries/star/QcomPkg/Drivers/ProjectInfoDxe/ProjectInfoDxe.inf
  INF Binaries/star/QcomPkg/Drivers/DALSYSDxe/DALSYSDxe.inf
  INF Binaries/star/QcomPkg/Drivers/HALIOMMUDxe/HALIOMMUDxe.inf
  INF Binaries/star/QcomPkg/Drivers/HWIODxe/HWIODxe.inf

  INF MdeModulePkg/Universal/DevicePathDxe/DevicePathDxe.inf
  INF MdeModulePkg/Universal/Disk/DiskIoDxe/DiskIoDxe.inf
  INF MdeModulePkg/Universal/Disk/PartitionDxe/PartitionDxe.inf
  INF FatPkg/EnhancedFatDxe/Fat.inf
  INF MdeModulePkg/Universal/Disk/UnicodeCollation/EnglishDxe/EnglishDxe.inf

  INF Binaries/star/QcomPkg/Drivers/UFSDxe/UFSDxe.inf
  INF Binaries/star/QcomPkg/Drivers/CmdDbDxe/CmdDbDxe.inf
  INF Binaries/star/QcomPkg/Drivers/PwrUtilsDxe/PwrUtilsDxe.inf
  INF Binaries/star/QcomPkg/Drivers/RpmhDxe/RpmhDxe.inf
  INF Binaries/star/QcomPkg/Drivers/NpaDxe/NpaDxe.inf
  INF Binaries/star/QcomPkg/Drivers/ULogDxe/ULogDxe.inf
  INF Binaries/star/QcomPkg/Drivers/VcsDxe/VcsDxe.inf
  INF Binaries/star/QcomPkg/Drivers/ClockDxe/ClockDxe.inf
  INF Binaries/star/QcomPkg/Drivers/ICBDxe/ICBDxe.inf
  INF Binaries/star/QcomPkg/Drivers/SmemDxe/SmemDxe.inf
  INF MdeModulePkg/Universal/BdsDxe/BdsDxe.inf
  INF EmbeddedPkg/SimpleTextInOutSerial/SimpleTextInOutSerial.inf
  INF MdeModulePkg/Universal/PrintDxe/PrintDxe.inf
  INF MdeModulePkg/Universal/Console/ConPlatformDxe/ConPlatformDxe.inf
  INF MdeModulePkg/Universal/Console/ConSplitterDxe/ConSplitterDxe.inf
  INF MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf

!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/star/QcomPkg/Drivers/CPRDxe/CPRDxe.inf
!endif
  INF Binaries/star/QcomPkg/Drivers/GpiDxe/GpiDxe.inf
  INF Binaries/star/QcomPkg/Drivers/I2CDxe/I2CDxe.inf
  INF Binaries/star/QcomPkg/Drivers/SPIDxe/SPIDxe.inf
  INF Binaries/star/QcomPkg/Drivers/SPMIDxe/SPMIDxe.inf
  INF Binaries/star/QcomPkg/Drivers/PmicDxe/PmicDxeLa.inf
  INF Binaries/star/QcomPkg/Drivers/SdccDxe/SdccDxe.inf
  INF Binaries/star/QcomPkg/Drivers/TLMMDxe/TLMMDxe.inf
  INF Binaries/star/QcomPkg/Drivers/FeatureEnablerDxe/FeatureEnablerDxe.inf

!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/star/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif

  INF Binaries/star/QcomPkg/Drivers/ButtonsDxe/ButtonsDxe.inf
  INF Binaries/star/QcomPkg/Drivers/ChargerExDxe/ChargerExDxe.inf
  INF Binaries/star/QcomPkg/Drivers/IPCCDxe/IPCCDxe.inf
  INF Binaries/star/QcomPkg/Drivers/GLinkDxe/GLinkDxe.inf
  INF Binaries/star/QcomPkg/Drivers/PmicGlinkDxe/PmicGlinkDxe.inf
  INF Binaries/star/QcomPkg/Drivers/QcomChargerDxe/QcomChargerDxeLA.inf
  INF Binaries/star/QcomPkg/Drivers/UsbPwrCtrlDxe/UsbPwrCtrlDxe.inf
  INF Binaries/star/QcomPkg/Drivers/TsensDxe/TsensDxe.inf
  INF Binaries/star/QcomPkg/Drivers/DDRInfoDxe/DDRInfoDxe.inf
  INF Binaries/star/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe.inf
  INF Binaries/star/QcomPkg/Drivers/XhciPciEmulationDxe/XhciPciEmulationDxe.inf
  INF Binaries/star/QcomPkg/Drivers/XhciDxe/XhciDxe.inf

  INF MdeModulePkg/Bus/Usb/UsbBusDxe/UsbBusDxe.inf
  INF MdeModulePkg/Bus/Usb/UsbKbDxe/UsbKbDxe.inf
  INF MdeModulePkg/Bus/Usb/UsbMassStorageDxe/UsbMassStorageDxe.inf

  INF Binaries/star/QcomPkg/Drivers/UsbMsdDxe/UsbMsdDxe.inf
  INF Binaries/star/QcomPkg/Drivers/UsbDeviceDxe/UsbDeviceDxe.inf
  INF Binaries/star/QcomPkg/Drivers/UsbConfigDxe/UsbConfigDxe.inf
  INF Binaries/star/QcomPkg/Drivers/UsbInitDxe/UsbInitDxe.inf
  INF Binaries/star/QcomPkg/Drivers/UCDxe/UCDxe.inf
  INF Binaries/star/QcomPkg/Drivers/RNGDxe/RngDxe.inf
  #INF Binaries/star/QcomPkg/Drivers/PILDxe/PILDxe.inf
  INF Binaries/star/QcomPkg/Drivers/PILProxyDxe/PILProxyDxe.inf
  INF Binaries/star/QcomPkg/Drivers/SPSSDxe/SPSSDxe.inf

!if $(UNIXNU_PAYLOAD) == 1
  INF UniXNUPkg/Driver/UniXNURamDiskDxe/UniXNURamDiskDxe.inf
  INF UniXNUPkg/Driver/UniXNUDxe/UniXNUDxe.inf
  INF UniXNUPkg/Application/UniXNU/UniXNU.inf
  INF DarwinBootPkg/Driver/DarwinBoot.inf
!endif
