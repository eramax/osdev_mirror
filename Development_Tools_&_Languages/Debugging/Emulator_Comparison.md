---
title: "Emulator Comparison"
date: "8 September 2020, at 02:50."
---

This is a comparison of the various emulators that you can use to [test your operating system](../../Uncategorized/Testing.md "Testing") without having to reboot your computer or risk your hardware.

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

## Contents

* [1 General](Emulator_Comparison.md)
* [2 Supported Host Platforms](Emulator_Comparison.md)
* [3 Supported Guest Systems](Emulator_Comparison.md)
* [4 Supported Hardware](Emulator_Comparison.md)
* [5 Supported Disk Image Formats](Emulator_Comparison.md)

## General

|  | Cost/License | Method | Debugging | Configuration |
| --- | --- | --- | --- | --- |
| [Bochs](Bochs.md "Bochs") | Free / LGPL | Full emulation (slow) | Yes, built-in | Command line, script file, interactive menus |
| [QEMU](QEMU.md "QEMU") | Free / GPL | Emulation/dynamic translation | Yes, via [GDB](GDB.md "GDB") stub | Command line (optional GUI) |
| [VirtualBox](VirtualBox.md "VirtualBox") | Free / mixed | Virtualization | Yes, built-in | GUI, command line (optional) |
| [Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") | Free | Virtualization (on PC), Emulation (on Mac) | No | GUI, command line (optional) |
| [VMWare Virtual Server 2](https://wiki.osdev.org/index.php?title=VMWare_Virtual_Server_2&action=edit&redlink=1 "VMWare Virtual Server 2 (page does not exist)") | Free | Virtualization | Yes, via [GDB](GDB.md "GDB") stub | Web interface, non-free Windows client (VI3) |
| [Microsoft Hyper-V](https://wiki.osdev.org/index.php?title=Microsoft_Hyper-V&action=edit&redlink=1 "Microsoft Hyper-V (page does not exist)") | Free | Virtualization, Emulation on legacy devices | Yes, via WinDBG | GUI, command line (PowerShell) |

Overall, VirtualBox offers the richest set of features, along with very fast performance. Bochs is by far the slowest, but that is because of its full emulation, which gives it the highest accuracy.

None of them are necessarily "better" than the others. This comparison is just to point out their differences. It can't hurt to use more than one emulator (or several), in order to test your OS on a variety of platforms without using real hardware.

## Supported Host Platforms

|  | Windows | Linux (x86) | Mac OS X | Others |
| --- | --- | --- | --- | --- |
| [Bochs](Bochs.md "Bochs") | Yes (binaries) | Yes (binaries) | Yes (must compile source code) | Others (by source code) |
| [QEMU](QEMU.md "QEMU") | Yes | Yes | Yes | PowerPC and others (by source code) |
| [VirtualBox](VirtualBox.md "VirtualBox") | Yes | Yes | Yes | Solaris |
| [Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") | Yes\* | No | Maybe (yes for PowerPCs, no for Intel Macs) | \* requires AMD-VT or Intel VM support |
| [VMWare Virtual Server 2](https://wiki.osdev.org/index.php?title=VMWare_Virtual_Server_2&action=edit&redlink=1 "VMWare Virtual Server 2 (page does not exist)") | Yes | Yes | No | No |
| [Microsoft Hyper-V](https://wiki.osdev.org/index.php?title=Microsoft_Hyper-V&action=edit&redlink=1 "Microsoft Hyper-V (page does not exist)") | Yes | No | No | No |

## Supported Guest Systems

|  | x86-32 | x86-64 | Others |
| --- | --- | --- | --- |
| [Bochs](Bochs.md "Bochs") | Yes | Yes | No |
| [QEMU](QEMU.md "QEMU") | Yes | Yes | Yes: ARM, SPARC, MIPS, MIPS64, m68k, PowerPC |
| [VirtualBox](VirtualBox.md "VirtualBox") | Yes | Yes | No |
| [Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") | Yes | No | No |
| [VMWare Virtual Server 2](https://wiki.osdev.org/index.php?title=VMWare_Virtual_Server_2&action=edit&redlink=1 "VMWare Virtual Server 2 (page does not exist)") | Yes | Yes | No |
| [Microsoft Hyper-V](https://wiki.osdev.org/index.php?title=Microsoft_Hyper-V&action=edit&redlink=1 "Microsoft Hyper-V (page does not exist)") | Yes | Yes | No |

## Supported Hardware

|  | [SMP](../../Uncategorized/SMP.md "SMP") | Graphics support | Sound | Network | USB |
| --- | --- | --- | --- | --- | --- |
| [Bochs](Bochs.md "Bochs") | Yes (up to 8) | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), [VGA](../../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") (partial), [BGA](../../Hardware_&_Drivers/Video/BGA.md "BGA"), Cirrus Logic GD54xx | SB-16 | NE2000 | Yes |
| [QEMU](QEMU.md "QEMU") | Yes | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), [VGA](../../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") (partial), Cirrus Logic GD54xx, (BGA?) | SB-16, ES1370 | RealTek 8139C | Yes |
| [VirtualBox](VirtualBox.md "VirtualBox") | Yes | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), OpenGL virtualization, [VGA](../../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") (decent), BGA, VBoxVideo | SB-16 and AC'97 | Several different NICs | Yes |
| [Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") | No ? | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), [VGA](../../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") (very good), [S3 Trio64V2](https://wiki.osdev.org/User:Combuster/Trio64_Hardware "User:Combuster/Trio64 Hardware") | SB-16 | DEC 21140 | Yes |
| [VMWare Virtual Server 2](https://wiki.osdev.org/index.php?title=VMWare_Virtual_Server_2&action=edit&redlink=1 "VMWare Virtual Server 2 (page does not exist)") | Yes | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), VMWare Guest Tools video driver | Yes | Yes | Yes |
| [Microsoft Hyper-V](https://wiki.osdev.org/index.php?title=Microsoft_Hyper-V&action=edit&redlink=1 "Microsoft Hyper-V (page does not exist)") | Yes | [VBE](../../Uncategorized/Getting_VBE_Mode_Info.md "Getting VBE Mode Info"), ??? | Yes | Yes | No |

## Supported Disk Image Formats

This chart shows the file formats for an emulated hard disk. The emulators usually support only a flat image for a floppy and an ISO image file for CD-ROMs.

|  | Flat | Concatenated | Sparse/Stackable | Journaling | Growing | VMWare format |
| --- | --- | --- | --- | --- | --- | --- |
| [Bochs](Bochs.md "Bochs") | Yes | Yes | Yes | Yes | Yes | Yes |
| [QEMU](QEMU.md "QEMU") | Yes | No | Yes | No | No | Yes |
| [VirtualBox](VirtualBox.md "VirtualBox") | Yes | No | No | No | Yes | Yes |
| [Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") | Yes | No | Yes | No | Yes | No |

* A flat image offers no special features and takes up the full amount of disk space that it emulates.
* The concatenated format allows several separate files to emulate one combined hard disk; useful for partitions.
* A sparse image does not store blank space, so you could emulate a 1 GB hard disk, but it would only take up 200 MB of space if it had 800 MB free space.
* Stackable images allow a "base" read-only image. Any changes are stored in a new image that is layered on top. Useful if you want to remove any changes to a "good" disk.
* Journaling images keep track of changes made by each session, and they can be undone/redone in order.
* Growing images are similar to sparse images. They start small when the emulated disk is empty and expand as more data is written.
* Apparently, the VMWare format for disks is popular because several emulators support it.

Retrieved from "<https://wiki.osdev.org/index.php?title=Emulator_Comparison&oldid=25140>"
