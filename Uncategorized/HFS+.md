---
title: "HFS+"
date: "1 September 2015, at 22:29."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=HFS%2B&action=edit) to it. |  |

| [Filesystems](../OS_Development_&_Theory/Filesystems/File_Systems.md "File Systems") |
| --- |
| Virtual Filesystems |
| [VFS](../OS_Development_&_Theory/Filesystems/VFS.md "VFS") |
| Disk Filesystems |
| [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") [12](FAT12.md "FAT12")/[16](FAT16.md "FAT16")/[32](FAT32.md "FAT32"), [VFAT](VFAT.md "VFAT"), [ExFAT](../OS_Development_&_Theory/Filesystems/ExFAT.md "ExFAT")  [Ext 2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2")/[3](../OS_Development_&_Theory/Filesystems/Ext3.md "Ext3")/[4](../OS_Development_&_Theory/Filesystems/Ext4.md "Ext4")  [LEAN](LEAN.md "LEAN")  [HPFS](HPFS.md "HPFS")  [NTFS](../OS_Development_&_Theory/Filesystems/NTFS.md "NTFS")  [HFS](../OS_Development_&_Theory/Filesystems/HFS.md "HFS")  HFS+  [MFS](MFS.md "MFS")  [ReiserFS](ReiserFS.md "ReiserFS")  [FFS (Amiga)](FFS_(Amiga).md "FFS (Amiga)")  [FFS (BSD)](FFS_(BSD).md "FFS (BSD)")/[UFS](UFS.md "UFS")  [BeFS](BeFS.md "BeFS")  [BFS](BFS.md "BFS")  [XFS](XFS.md "XFS")  [SFS](SFS.md "SFS")  [ZDSFS](ZDSFS.md "ZDSFS")  [ZFS](../OS_Development_&_Theory/Filesystems/ZFS.md "ZFS")  [USTAR](USTAR.md "USTAR") |
| CD/DVD Filesystems |
| [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660")  [Joliet](Joliet.md "Joliet")  [UDF](../OS_Development_&_Theory/Filesystems/UDF.md "UDF") |
| [Network Filesystems](../OS_Development_&_Theory/Filesystems/Network_Filesystems.md "Category:Network Filesystems") |
| [NFS](NFS.md "NFS")  [RFS](RFS.md "RFS")  [AFS](AFS.md "AFS") |
| Flash Filesystems |
| [JFFS2](../OS_Development_&_Theory/Filesystems/JFFS2.md "JFFS2")  [YAFFS](YAFFS.md "YAFFS") |

HFS+ is the successor of [HFS](../OS_Development_&_Theory/Filesystems/HFS.md "HFS"), and was introduced by Apple in Mac OS 8.1. The main reason is support for larger disks than HFS and allowing for more than the rather poor limit of 65 thousand files, but it also has support for [journaling](Journaling.md "Journaling") and links. The format is described in Apple's "legacy" documentation, as technote 1150.

sectors 0 & 1 are the boot sectors.
sector 2 has the volume header

## External Links

* [TN1150 - HFS Plus Volume Format](https://developer.apple.com/legacy/library/technotes/tn/tn1150.html#//apple_ref/doc/uid/DTS10002989)

Retrieved from "<https://wiki.osdev.org/index.php?title=HFS%2B&oldid=18331>"
