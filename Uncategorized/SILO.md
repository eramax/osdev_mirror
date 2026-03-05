---
title: "SILO"
date: "11 February 2017, at 20:51."
---

## Contents

* [1 What is SILO](#what-is-silo)
* [2 SILO usage](#silo-usage)
* [3 Installation](#installation)
* [4 Caveats](#caveats)
* [5 Links](#links)

## What is SILO

SILO stands for "Sparc Improved boot LOader", it is a Linux [bootloader](../Booting_&_Firmware/Bootloaders/Bootloader.md "Bootloader") on [SPARC](https://wiki.osdev.org/index.php?title=SPARC&action=edit&redlink=1 "SPARC (page does not exist)") and [UltraSPARC](../Architecture/Other_Architectures/UltraSPARC.md "UltraSPARC") platforms.
SILO can load Linux, Solaris from [ext2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2"), [ext3](../OS_Development_&_Theory/Filesystems/Ext3.md "Ext3"), [FFS\_(BSD)](FFS_(BSD).md "FFS (BSD)"), [ISO\_9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660") and ROMFS

SILO is capable of booting uncompressed or gzipped kernel images from the filesystems it supports.

## SILO usage

When SILO is loaded at the boot prompt the path to the image to be booted can be passed manually or via an alias from the silo.conf file. Pressing tab lists aliases in the silo.conf file. Typing "halt" sends you back to the boot prom. Pressing "enter" or "return" boots the defualt image.

## Installation

To create a bootable cdrom image for [QEMU](../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU") or real hardware. Note that second.b (the secondary bootblock) and silo.conf need to be edited to reflect your target filesystem and should be in the boot directory of the target filesystem.

```
mkisofs -G /boot/isofs.b -B ... -r -o IMAGENAME DIRECTORY_TREE
```

For floppy drive images.
The following should be done with silo on an actual [SPARC](https://wiki.osdev.org/index.php?title=SPARC&action=edit&redlink=1 "SPARC (page does not exist)") or emulated machine. Another option is to try and get intelsilo to work.
[genromfs](https://wiki.osdev.org/index.php?title=Genromfs&action=edit&redlink=1 "Genromfs (page does not exist)") should be downloaded and installed if you have not already done so.

```
genromfs -d floppy/ -f /dev/ram -A 2048,/.. -a 512 -V 'My installation disk'
mount -t romfs /dev/ram /mnt
silo -r /mnt -F -i /boot/fd.b -b /boot/second.b -C /etc/silo.conf
umount /mnt
dd if=/dev/ram of=floppy.img bs=1440k count=1
```

## Caveats

SILO can only load images within the first 1GB of a disk. This means that partitions and or files beyond 1GB are not bootable.

## Links

* [SILO Source code mirrored by CLFS](http://lfs-matrix.com/pub/clfs/clfs-packages/svn/silo-1.4.14.tar.bz2)
* <http://tldp.org/HOWTO/SPARC-HOWTO-17.html>
* <http://www.gentoo.org/doc/en/handbook/handbook-sparc.xml?part=1&chap=10>
* [Sparc Overview](../Architecture/Other_Architectures/Sparc_Overview.md "Sparc Overview")

Retrieved from "<https://wiki.osdev.org/index.php?title=SILO&oldid=20389>"
