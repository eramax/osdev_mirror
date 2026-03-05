---
title: "YAFFS"
date: "7 June 2024, at 13:40."
---

| [Filesystems](../OS_Development_&_Theory/Filesystems/File_Systems.md "File Systems") |
| --- |
| Virtual Filesystems |
| [VFS](../OS_Development_&_Theory/Filesystems/VFS.md "VFS") |
| Disk Filesystems |
| [FAT](../OS_Development_&_Theory/Filesystems/FAT.md "FAT") [12](FAT12.md "FAT12")/[16](FAT16.md "FAT16")/[32](FAT32.md "FAT32"), [VFAT](VFAT.md "VFAT"), [ExFAT](../OS_Development_&_Theory/Filesystems/ExFAT.md "ExFAT")  [Ext 2](../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2")/[3](../OS_Development_&_Theory/Filesystems/Ext3.md "Ext3")/[4](../OS_Development_&_Theory/Filesystems/Ext4.md "Ext4")  [LEAN](LEAN.md "LEAN")  [HPFS](HPFS.md "HPFS")  [NTFS](../OS_Development_&_Theory/Filesystems/NTFS.md "NTFS")  [HFS](../OS_Development_&_Theory/Filesystems/HFS.md "HFS")  [HFS+](HFS+.md "HFS+")  [MFS](MFS.md "MFS")  [ReiserFS](ReiserFS.md "ReiserFS")  [FFS (Amiga)](FFS_(Amiga).md "FFS (Amiga)")  [FFS (BSD)](FFS_(BSD).md "FFS (BSD)")/[UFS](UFS.md "UFS")  [BeFS](BeFS.md "BeFS")  [BFS](BFS.md "BFS")  [XFS](XFS.md "XFS")  [SFS](SFS.md "SFS")  [ZDSFS](ZDSFS.md "ZDSFS")  [ZFS](../OS_Development_&_Theory/Filesystems/ZFS.md "ZFS")  [USTAR](USTAR.md "USTAR") |
| CD/DVD Filesystems |
| [ISO 9660](../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660")  [Joliet](Joliet.md "Joliet")  [UDF](../OS_Development_&_Theory/Filesystems/UDF.md "UDF") |
| [Network Filesystems](../OS_Development_&_Theory/Filesystems/Network_Filesystems.md "Category:Network Filesystems") |
| [NFS](NFS.md "NFS")  [RFS](RFS.md "RFS")  [AFS](AFS.md "AFS") |
| Flash Filesystems |
| [JFFS2](../OS_Development_&_Theory/Filesystems/JFFS2.md "JFFS2")  YAFFS |

YAFFS (Yet Another Flash File System) is a file system designed for flash media. There are two versions of YAFFS - YAFFS1 and YAFFS2.

Flash media has the benefit that seek time is virtually non-existent - so data can be as fragmented and scattered as much as it likes without affecting performance. This makes it unsuited for non-flash media that requires seeking. It is purposely designed to not try to reclaim space until the disk is near full - as flash memory has a limited number of re-writes so it becomes advantageous to stretch data out across the disk as much as possible.

YAFFS has the benefit of requiring no formatting. A device simply erased to 0 can be mounted and used as a valid YAFFS file system.

YAFFS writes whole pages (also called chunks) to flash media at a time.

YAAFS implementations are recommended to maintain a tree structure in memory of the physical locations of each chunks for fast look up.

Mounting requires scanning every page in the entire media to construct the internal tree structure. As flash memory has no seek time, this is fast.

## YAFFS2

YAFFS2 is an extension of YAFFS1. It features the following differences:

* Support for media with large pages. Internal structures in YAFFS2 are not fixed to assume 512 byte sizing.

* Support for write once media. A block sequence number is added to each written page. Older pages can be logically overwritten without physically overwriting them.

## External links

* [YAFFS official website](http://www.yaffs.net/)
  + [YAFFS 2 Specification and Development Notes](http://www.yaffs.net/yaffs-2-specification-and-development-notes)
* [Introducing YAFFS, the first NAND-specific flash file system](http://www.linuxdevices.com/articles/AT9680239525.html)
* [YAFFS Wikipedia Article](https://en.wikipedia.org/wiki/YAFFS)

Retrieved from "<https://wiki.osdev.org/index.php?title=YAFFS&oldid=29106>"
