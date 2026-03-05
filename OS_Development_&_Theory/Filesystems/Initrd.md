---
title: "Initrd"
date: "9 July 2023, at 18:43."
---

| [Filesystems](File_Systems.md "File Systems") |
| --- |
| Virtual Filesystems |
| [VFS](VFS.md "VFS") |
| Disk Filesystems |
| [FAT](FAT.md "FAT") [12](../../Uncategorized/FAT12.md "FAT12")/[16](../../Uncategorized/FAT16.md "FAT16")/[32](../../Uncategorized/FAT32.md "FAT32"), [VFAT](../../Uncategorized/VFAT.md "VFAT"), [ExFAT](ExFAT.md "ExFAT")  [Ext 2](Ext2.md "Ext2")/[3](Ext3.md "Ext3")/[4](Ext4.md "Ext4")  [LEAN](../../Uncategorized/LEAN.md "LEAN")  [HPFS](../../Uncategorized/HPFS.md "HPFS")  [NTFS](NTFS.md "NTFS")  [HFS](HFS.md "HFS")  [HFS+](../../Uncategorized/HFS+.md "HFS+")  [MFS](../../Uncategorized/MFS.md "MFS")  [ReiserFS](../../Uncategorized/ReiserFS.md "ReiserFS")  [FFS (Amiga)](../../Uncategorized/FFS_(Amiga).md "FFS (Amiga)")  [FFS (BSD)](../../Uncategorized/FFS_(BSD).md "FFS (BSD)")/[UFS](../../Uncategorized/UFS.md "UFS")  [BeFS](../../Uncategorized/BeFS.md "BeFS")  [BFS](../../Uncategorized/BFS.md "BFS")  [XFS](../../Uncategorized/XFS.md "XFS")  [SFS](../../Uncategorized/SFS.md "SFS")  [ZDSFS](../../Uncategorized/ZDSFS.md "ZDSFS")  [ZFS](ZFS.md "ZFS")  [USTAR](../../Uncategorized/USTAR.md "USTAR") |
| CD/DVD Filesystems |
| [ISO 9660](ISO_9660.md "ISO 9660")  [Joliet](../../Uncategorized/Joliet.md "Joliet")  [UDF](UDF.md "UDF") |
| [Network Filesystems](Network_Filesystems.md "Category:Network Filesystems") |
| [NFS](../../Uncategorized/NFS.md "NFS")  [RFS](../../Uncategorized/RFS.md "RFS")  [AFS](../../Uncategorized/AFS.md "AFS") |
| Flash Filesystems |
| [JFFS2](JFFS2.md "JFFS2")  [YAFFS](../../Uncategorized/YAFFS.md "YAFFS") |

The term **initrd** stands for "initial ramdisk". Basically, it is simply a file loaded into memory which the OS uses as a filesystem containing stuff necessary for it to boot.

## Contents

* [1 Uses of an initrd](#uses-of-an-initrd)
* [2 Setting up an initrd](#setting-up-an-initrd)
  + [2.1 Setup in a multiboot-compliant kernel](#setup-in-a-multiboot-compliant-kernel)
  + [2.2 Setup in custom-booted kernels](#setup-in-custom-booted-kernels)
* [3 Alternatives](#alternatives)
* [4 See Also](#see-also)
  + [4.1 Articles](#articles)
  + [4.2 External Links](#external-links)

## Uses of an initrd

Usually, initial ramdisks are used by [Modular Kernels](../OS_Design/Modular_Kernel.md "Modular Kernel") and [Microkernels](../OS_Design/Microkernel.md "Microkernel"), which commonly face a chicken-or-egg problem at boot time: the kernel needs to load its modules from disk, but these modules include the driver that normally allows the kernel to access that disk (although this applies to any other media). An initrd is an elegant solution to this problem: the boot disk driver is stored within the initrd, which is loaded along with the kernel. Then, when the kernel boots, it retrieves the initrd in memory, loads the boot disk driver from it, and uses the freshly loaded driver to load the rest of its modules. This is the solution used by Linux (not the early versions), as well as many hobby OSes.

## Setting up an initrd

An initrd is simply a file containing some sort of minimalistic filesystem (if it can be called so). Such a filesystem totally depends on the operating system and its version, but is usually some archive format (compressed or not) such as [tar](../../Uncategorized/Tar.md "Tar"), which has the advantage of being very simple to generate using the *tar* command, a simplistic filesystem such as [SFS](../../Uncategorized/SFS.md "SFS"), or just a custom format. The good news is that this custom filesystem can be very simple: in fact, it doesn't need the complications of usual filesystems, such as addition, modification or deletion of files, and the parsing logic can be very simple.

### Setup in a multiboot-compliant kernel

If you are using a [Multiboot](../../Booting_&_Firmware/Boot/Multiboot.md "Multiboot")-compliant kernel, then most of the job is already performed by your bootloader (e.g. [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB")). All you have to do is tell the bootloader to load the initrd along with your kernel as a [Multiboot](../../Booting_&_Firmware/Boot/Multiboot.md "Multiboot") module (for GRUB, this setting is found in grub.cfg), and use the [Multiboot](../../Booting_&_Firmware/Boot/Multiboot.md "Multiboot") structure to find where it has been loaded.

A [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") script would look similar to this:

```makefile
menuentry "myos" {
	multiboot /boot/myos.bin
	module  /boot/myos.initrd
}
```

### Setup in custom-booted kernels

If you are using a custom bootloader, then you will have to load the initrd yourself. You can either load it at a fixed address and hardcode it into the kernel, or determine that address dynamically, and pass it to the kernel.

As an alternative, you can use the *cat* command to concatenate your kernel image and initrd image, and modify the linker script to setup a constant as the ending address of your kernel, which will match the loading address of your initrd, or just write a simple program to convert your initrd image into a C header containing a byte array containing its bytes, and include that into your kernel.

## Alternatives

If you can't (or just don't want to) use an initrd, you can also use a reserved boot partition (which is much the same thing, except you'll need the disk driver before), or just build certain modules directly into the kernel, which might be a bad idea because changing filesystem or disk will require the kernel to be recompiled with different modules, unless you prefer to hard-build several disk drivers into your kernel, which will increase boot time.

The article on [Modular Kernels](../OS_Design/Modular_Kernel.md "Modular Kernel") shortly describes some other alternative solutions.

## See Also

### Articles

* [tar](../../Uncategorized/Tar.md "Tar") archive format
* [SFS](../../Uncategorized/SFS.md "SFS") — simple filesystem implementation
* [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT") loader that can load tar, cpio, [James Molloy](http://jamesmolloy.co.uk/tutorial_html/8.-The%20VFS%20and%20the%20initrd.html)'s and SFS initrds

### External Links

* [cpio](https://en.wikipedia.org/wiki/Cpio) archive format
* [SquashFS](https://en.wikipedia.org/wiki/SquashFS) — filesystem designed for small disks
* [CramFS](https://en.wikipedia.org/wiki/Cramfs) — filesystem designed for compressed ram disks

Retrieved from "<https://wiki.osdev.org/index.php?title=Initrd&oldid=28032>"
