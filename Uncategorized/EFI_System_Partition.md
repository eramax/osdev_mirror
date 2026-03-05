---
title: "EFI System Partition"
date: "9 July 2023, at 16:07."
---

The EFI System Partition (ESP) is a dedicated partition on [GPT](GPT.md "GPT"). Usually a small one (32-256MiB), located at the beginning of the disk and its partition record at the beginning of the GPT.

## Contents

* [1 Identify](EFI_System_Partition.md)
* [2 Format](EFI_System_Partition.md)
* [3 Access](EFI_System_Partition.md)
* [4 Important Files on ESP](EFI_System_Partition.md)
* [5 See Also](EFI_System_Partition.md)
  + [5.1 Articles](EFI_System_Partition.md)
  + [5.2 External Links](EFI_System_Partition.md)

## Identify

Unlike normal bootable partitions, which have the attribute flag bit 2 set, ESP is identified by its GUID, which is

```
C12A7328-F81F-11D2-BA4B-00A0C93EC93B
```

## Format

In theory ESP can be formatted to any [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") file system, [FAT12](FAT12.md "FAT12")/[16](FAT16.md "FAT16")/[32](FAT32.md "FAT32"). In reality most firmware only support FAT32, and some platforms with limited resources may support [FAT16](FAT16.md "FAT16") too. [FAT12](FAT12.md "FAT12") is very rarely implemented, and it's safe to assume it won't work on a real hardware.

There's one notable exception, Apple machines (like iMac and MacBooks) use a special firmware which only accepts [HFS+](HFS+.md "HFS+") file system on the EFI System Partition.

## Access

In the EFI Shell, the ESP is the very first file system, denoting as *FS0:*. [GRUB](../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") and [ELILO](http://elilo.sourceforge.net) recognize ESP, and they install their files there by default. Other boot loaders, like [rEFInd](http://www.rodsbooks.com/refind/) can only work if ESP exists.
From your application, you can use the [EFI\_SIMPLE\_FILESYSTEM\_PROTOCOL](../Booting_&_Firmware/Firmware/Loading_files_under_UEFI.md "Loading files under UEFI") to access files on the ESP programmatically.

## Important Files on ESP

* FS0:\STARTUP.NSH - an EFI Shell script, similar to MS-DOS autoexec.bat
* FS0:\BOOTMGR.EFI - the EFI boot manager
* FS0:\BOOT\BOOTX86.EFI - the default x86\_32 boot loader
* FS0:\BOOT\BOOTX64.EFI - the default x86\_64 boot loader

To avoid filename clashes, you should not create files in the root directory of ESP. The specification mandates that root directory is for vendor directories, like FS0:\APPLE, FS0:\MICROSOFT etc. Some applications (like GRUB) just creates a one level directory without vendor parent directory. Feel free to create a directory for your own OS, and put your files there.

## See Also

### Articles

* [UEFI](../Booting_&_Firmware/Firmware/UEFI.md "UEFI")
* [Bootable Disk](../Booting_&_Firmware/Boot/Bootable_Disk.md "Bootable Disk") - tutorial on how to create GPT

### External Links

* [Intel EFI specifications et al.](http://www.intel.com/technology/efi/)
* [Wikipedia: EFI System Partition](https://wikipedia.org/wiki/EFI_System_Partition "wikipedia:EFI System Partition")

Retrieved from "<https://wiki.osdev.org/index.php?title=EFI_System_Partition&oldid=27953>"
