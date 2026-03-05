---
title: "Disk Images"
date: "24 January 2022, at 01:55."
---

The best way for hobbyist os developers to test their systems is to use programs like [QEMU](../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU"), [Bochs](../Development_Tools_&_Languages/Debugging/Bochs.md "Bochs"), [VMware](../Development_Tools_&_Languages/Debugging/VMware.md "VMware") or [Virtual PC](Microsoft_Virtual_PC.md "Microsoft Virtual PC").

All of these common tools rely on using disk images (either floppy or hard disk). A disk image is nothing more than a file whose content reflects the layout of a disk and that the tool will use as if it was a physical device. E.g. A floppy image typically is 1.44MB large and its 512 first bytes consist of the 'floppy's boot sector. The different sub-pages should tell you how to create such images from real disks and use them under the most common operating systems.

## Contents

* [1 Tools](#tools)
* [2 Floppy disk images](#floppy-disk-images)
* [3 CD images](#cd-images)
* [4 Handling of Partition Tables in images.](#handling-of-partition-tables-in-images)
* [5 Images with preinstalled GRUB](#images-with-preinstalled-grub)
* [6 Pre-made Images to test your code with](#pre-made-images-to-test-your-code-with)
* [7 Links](#links)

## Tools

These programs can help you with the management of disk images

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Linux | Windows | BSD | Mac OS X | [File Systems](../OS_Development_&_Theory/Filesystems/Filesystems_1.md "Category:Filesystems") Supported |
| [BFI](BFI.md "BFI") | No | Yes | No | No | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") |
| [fat\_imgen](../OS_Development_&_Theory/Filesystems/Fat_imgen.md "Fat imgen") | Yes | Yes | Yes | Yes | [FAT12](FAT12.md "FAT12") |
| [File Disk](File_Disk.md "File Disk") | No | Yes | No | No | Anything supported by Windows |
| [FUSE](FUSE.md "FUSE") [1](Disk_Images.md) | Yes | Yes | Yes | Yes | Literally anything, including your own FS |
| [hdiutil](Hdiutil.md "Hdiutil") | No | No | No | Yes | [HFS](../OS_Development_&_Theory/Filesystems/HFS.md "HFS") HFS+ HFS+J HFSX [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") [UFS](UFS.md "UFS") |
| [ImDisk](https://wiki.osdev.org/index.php?title=ImDisk&action=edit&redlink=1 "ImDisk (page does not exist)") | No | Yes | No | No | Anything supported by Windows |
| [Loopback Device](Loopback_Device.md "Loopback Device") | Yes | No | Yes | Yes | Anything supported by the kernel |
| [MagicISO](MagicISO.md "MagicISO") | No | Yes | No | No | ISO 9660, Rock Ridge, HFS/HFS+, Joilet, UDF, XBOX DVD FS |
| [mkisofs](Mkisofs.md "Mkisofs") | Yes | Yes | Yes | Yes | [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660") |
| [MTools](MTools.md "MTools") | Yes | Yes | Yes | Yes | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") |
| [Ultimate](https://www.fysnet.net/ultimate/index.htm) | No | Yes | No | No | [MBR](MBR.md "MBR"), [GPT](GPT.md "GPT"), [eMBR](https://www.fysnet.net/fysos_embr.htm), [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660"), [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT"), [ExFAT](../OS_Development_&_Theory/Filesystems/ExFAT.md "ExFAT"), [NTFS](../OS_Development_&_Theory/Filesystems/NTFS.md "NTFS"), [LEAN](https://www.fysnet.net/leanfs/index.php), [FYSFS](https://www.fysnet.net/fysfs.htm), [SFS](SFS.md "SFS"), [Ext2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2") |
| [Virtual Floppy Disk](../Hardware_&_Drivers/Storage/Virtual_Floppy_Disk.md "Virtual Floppy Disk") | No | Yes | No | No | Anything supported by Windows |
| [Win Image](Win_Image.md "Win Image") | No | Yes | No | No | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660") |

Note 1: FUSE is not an application, but a shared library and a set of applications; one for each file system. You can also write your own if you'd like. They are easy to use as they mount a disk partition or image file on a directory, and you can manipulate the files in the image with standard tools afterwards.

If you want to write/burn an image to media you can use one of the following tools:

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | Linux | Windows | BSD | Mac OS X | Notes |
| dd | Yes | Yes (Using [Cygwin](Cygwin.md "Cygwin")) | Yes | Yes |
| [Rawwrite](Rawwrite.md "Rawwrite") | No | Yes | No | No | Floppy images only |
| [USBImager](https://gitlab.com/bztsrc/usbimager/) | Yes | Yes | Yes | Yes | very small, dependency-free and has a simple GUI |

## Floppy disk images

You can use 'dd' to create a blank floppy image.

```
dd if=/dev/zero of=floppy.flp bs=512 count=2880
```

## CD images

As of version 0.95, GNU [GRUB](../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") comes with support for no-emulation [El-Torito](../Booting_&_Firmware/Bootloaders/El-Torito.md "El-Torito") CD boot. Creating a CD image is much easier than working with floppy images and trying to stuff GRUB in them (and you get 650 meg more space too). Putting GRUB on a CD is now a simple matter of making a skeleton directory tree for the CD filesystem layout, copying the "stage2\_eltorito" file in there, and running mkisofs with a specialized command line. See the GRUB 0.95 info node [Installation > Making a GRUB bootable CD-ROM](http://www.gnu.org/software/grub/manual/html_node/Making-a-GRUB-bootable-CD_002dROM.html) for details. Much more humane than those floppy games.

There is also a tutorial about creating a [no-emulation El-Torito CD with GRUB](../Booting_&_Firmware/Bootloaders/Bootable_El-Torito_CD_with_GRUB_Legacy.md "Bootable El-Torito CD with GRUB Legacy").

## Handling of Partition Tables in images.

At the time of writing, only Apple's [hdiutil](Hdiutil.md "Hdiutil") and Plan 9's [partfs](http://9p.io/magic/man2html/8/partfs) can handle the mounting of partitions inside of an image cleanly. Linux users can use [a hack](Loopback_Device.md "Loopback Device") to skip over the MBR sector. In general, you can solve the partitioning information problem by using a separate image for one partition, then insert it into a larger image with partitioning data at the right place. This works because offsets are generally relative to the start of the partition.

There's a tutorial on [Bootable Disks](../Booting_&_Firmware/Boot/Bootable_Disk.md "Bootable Disk").

## Images with preinstalled GRUB

If you are looking for a ready-made floppy image with GRUB already installed, such has been set up by MartinBaute, and is available from the following mirrors:

* LibOSDK project at <http://download.berlios.de/libosdk/fd.img.bz2> (GRUB 0.96) [broken link]
* Clicker project at <http://sourceforge.net/projects/clicker/files/miscellaneous/GRUB%20bootdisk%20(by%20Solar)/solar_grub_disk.zip/download> (GRUB 0.95)
* Ubuntu "grub-rescue-pc" package at <http://packages.ubuntu.com/trusty/i386/grub-rescue-pc/download> (GRUB2 2.00) [broken link]

The images have GRUB stage1 / stage2 and an empty config file set up, so all you have to do is adding your binaries and editing the config file (see the [GRUB manual](http://www.gnu.org/software/grub/manual) for details).

The CD/DVD image on rdos.net has an embedded bootable floppy image and the required files in the root directory.

The Ubuntu "grub-rescue-pc" package is GRUB2, and has floppy, CDROM, and USB images.

## Pre-made Images to test your code with

The following is a list of pre-made images of various partitioning schemes and file systems.

The purpose of this list is to include images for testing your partitioning and file system code. In other words, can your code find and mount the given partitions/file systems on these images.

This is not a 'vanity' list, a list to simply add your image file. The ideal purpose of this list is for images with intentionally numerous partitions and/or partitioning schemes, and other types of images. However, images with single partitions are allowed. Please make sure--to the best of your knowledge--the partitioning scheme and file systems are correctly implemented before adding to this list. The intent is for others to **test their code on your image**, not to **test your image with their code.**

You are welcome to add your image URL, but please keep in mind the purpose of this list.

* Please compress the image and point the URL to the compressed image. ZIP, GZ/BZ, etc.
* Please do not include many other files. Keep it to the disk image itself. If you wish to include the source, place the source on the disk image itself.
* Please use (somewhat) permanent links. Do not add your image file if the URL will be broken in the near future.

|  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- |
| URL/Name | Partition Scheme | Sector Size | File System(s) | Compressed | Uncompressed | Notes |
| [Ultimate Test](https://www.fysnet.net/ultimate/demodisk.zip) | [eMBR](https://www.fysnet.net/fysos_embr.htm) | 512 | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT"), [ExFAT](../OS_Development_&_Theory/Filesystems/ExFAT.md "ExFAT"), [LEAN](https://www.fysnet.net/leanfs/index.php), [FYSFS](https://www.fysnet.net/fysfs.htm), [SFS](SFS.md "SFS"), [Ext2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2") | 5.5 Meg | 165 Meg | Test image for [Ultimate](https://www.fysnet.net/ultimate/index.htm) disk viewer |
| [fysos](https://www.fysnet.net/zips/fysos.zip) | [GPT](GPT.md "GPT"), floppy | 512 | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") | 8.2 Meg | 10 Meg/1.44 Meg | Single FAT 16 file system partition with a GPT partitioning Scheme |
| [Ultimate Test (4k)](https://www.fysnet.net/ultimate/four_k_sects.zip) | [GPT](GPT.md "GPT") | 4096 | [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT"), [LEAN](https://www.fysnet.net/leanfs/index.php) | 8.6 Meg | 86 Meg | FAT 16 & Lean file systems partitioned with a GPT partitioning Scheme (Using 4k Sector sizes) Boot EFI only. Legacy will not read 4k sector sizes. |

## Links

* Related thread in the forum: [Topic:10549](http://forum.osdev.org/viewtopic.php?t=10549 "topic:10549") You gonna find a nifty trick Brendan uses to build his own iso images - with NASM. (download missing)
* John Burger's [Demonstration](https://wiki.osdev.org/User:Johnburger/Demo "User:Johnburger/Demo") uses [NASM source code](ISO_1.md "User:Johnburger/Demo/Pad/ISO/ISO") to build his own ISO images too.

Retrieved from "<https://wiki.osdev.org/index.php?title=Disk_Images&oldid=26884>"
