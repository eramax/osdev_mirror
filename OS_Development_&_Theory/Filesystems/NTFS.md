---
title: "NTFS"
date: "8 January 2026, at 16:51."
---

| [Filesystems](File_Systems.md "File Systems") |
| --- |
| Virtual Filesystems |
| [VFS](VFS.md "VFS") |
| Disk Filesystems |
| [FAT](FAT.md "FAT") [12](../../Uncategorized/FAT12.md "FAT12")/[16](../../Uncategorized/FAT16.md "FAT16")/[32](../../Uncategorized/FAT32.md "FAT32"), [VFAT](../../Uncategorized/VFAT.md "VFAT"), [ExFAT](ExFAT.md "ExFAT")  [Ext 2](Ext2.md "Ext2")/[3](Ext3.md "Ext3")/[4](Ext4.md "Ext4")  [LEAN](../../Uncategorized/LEAN.md "LEAN")  [HPFS](../../Uncategorized/HPFS.md "HPFS")  NTFS  [HFS](HFS.md "HFS")  [HFS+](../../Uncategorized/HFS+.md "HFS+")  [MFS](../../Uncategorized/MFS.md "MFS")  [ReiserFS](../../Uncategorized/ReiserFS.md "ReiserFS")  [FFS (Amiga)](../../Uncategorized/FFS_(Amiga).md "FFS (Amiga)")  [FFS (BSD)](../../Uncategorized/FFS_(BSD).md "FFS (BSD)")/[UFS](../../Uncategorized/UFS.md "UFS")  [BeFS](../../Uncategorized/BeFS.md "BeFS")  [BFS](../../Uncategorized/BFS.md "BFS")  [XFS](../../Uncategorized/XFS.md "XFS")  [SFS](../../Uncategorized/SFS.md "SFS")  [ZDSFS](../../Uncategorized/ZDSFS.md "ZDSFS")  [ZFS](ZFS.md "ZFS")  [USTAR](../../Uncategorized/USTAR.md "USTAR") |
| CD/DVD Filesystems |
| [ISO 9660](ISO_9660.md "ISO 9660")  [Joliet](../../Uncategorized/Joliet.md "Joliet")  [UDF](UDF.md "UDF") |
| [Network Filesystems](Network_Filesystems.md "Category:Network Filesystems") |
| [NFS](../../Uncategorized/NFS.md "NFS")  [RFS](../../Uncategorized/RFS.md "RFS")  [AFS](../../Uncategorized/AFS.md "AFS") |
| Flash Filesystems |
| [JFFS2](JFFS2.md "JFFS2")  [YAFFS](../../Uncategorized/YAFFS.md "YAFFS") |

NTFS (**New Technology File System**) is [Windows NT](https://wiki.osdev.org/index.php?title=Windows_NT&action=edit&redlink=1 "Windows NT (page does not exist)")'s native file system. Based on [HPFS](../../Uncategorized/HPFS.md "HPFS"), it adds support for journaling, encryption, sparse files, transparent compression and security features such as access control lists. Filenames are encoded in UTF-16, case-insensitive, with a filename length limit of 255 code points excluding `/\:*"?<>|` and null (`\0`) which are reserved.

## Contents

* [1 About](#about)
* [2 Implementation](#implementation)
* [3 Structure](#structure)
* [4 See Also](#see-also)
  + [4.1 External Links](#external-links)

## About

NTFS doesn't only add security features to [HPFS](../../Uncategorized/HPFS.md "HPFS"). In NTFS, there is a lot more built-in redundancy. For example: in [HPFS](../../Uncategorized/HPFS.md "HPFS"), wiping out a sector in the wrong place can render the entire volume inaccessible. Support for multiple hard-links to a file (before NTFS, the only easy access was through the POSIX subsystem, but Windows 2000 (NT 5) added this to Win32 as well) was also added.

NTFS supports an arbitrary number of file forks (much like Mac OS, except Mac OS always has exactly 2 forks for each file).

[HPFS](../../Uncategorized/HPFS.md "HPFS") decrees that a cluster is always 512 bytes long and a cluster is always one sector. For the sake of performance and compatibility with some (especially Japanese) machines, NTFS allows sectors of different sizes. It also supports clusters of more than one sector, which can be beneficial on performance.

In short, NTFS' most significant changes:

* Better and more security.
* Multiple hard-links to one file.
* An arbitrary number of forks.
* Variable cluster and sectors sizes (usually resulting in better performance).

## Implementation

Due to its proprietary nature and lack of documentation, NTFS is a difficult file system to implement.

The NTFS-3G project (GPLv2-licensed) provides a [FUSE](../../Uncategorized/FUSE.md "FUSE")-based read/write implementation of the filesystem for Linux, BSD, MacOS and other operating systems.
Linux also support NTFS natively through the NTFS3 read/write driver since version 5.15.

## Structure

The NTFS format is built around "file" tables that allow both pre-defined and custom attributes to be stored and read by the operating system.

The NTFS boot sector is similar to other file systems, like FAT.

| Field | Type |
| --- | --- |
| JMP | int8\_t[3] |
| OEM System | char[8] |
| Bytes Per Sector | uint16\_t |
| Sectors Per Cluster | int8\_t |
| Reserved Sector Count | uint16\_t |
| Table Count | int8\_t |
| Root Entry Count | uint16\_t |
| Sector Count | uint16\_t |
| Media Type | int8\_t |
| Sectors Per Table | uint16\_t |
| Sectors Per Track | uint16\_t |
| Heads | uint16\_t |
| Hidden Sector Count | uint32\_t |
| Sector Count (32-bit) | uint32\_t |
| Reserved | uint32\_t |
| Sector Count (64-bit) | uint64\_t |

This is followed immediately by a NTFS specific header.

| Field | Type |
| --- | --- |
| Master File Table Cluster | uint64\_t |
| Master File Table Mirror Cluster | uint64\_t |
| Clusters Per Record | int8\_t |
| Reserved | int8\_t[3] |
| Clusters Per Index Buffer | int8\_t |
| Reserved | int8\_t[3] |
| Serial Number | uint64\_t |
| Checksum | uint32\_t |

Using the "Master File Table Cluster" and "Sectors Per Cluster" values, you can find the Master File Table. This table contains entries for every object in the file system, including files, folders, and the tables themselves. The size of each record in the Master File Table can be calculated using the "Clusters Per Record" and "Sectors Per Cluster" fields from the boot sector.

Each record starts with the same header structure.

| Field | Type |
| --- | --- |
| Record Type | char[4] |
| Update Sequence Offset | uint16\_t |
| Update Sequence Length | uint16\_t |
| Log File Sequence Number | uint64\_t |
| Record Sequence Number | uint16\_t |
| Hard Link Count | uint16\_t |
| Attributes Offset | uint16\_t |
| Flags | uint16\_t |
| Bytes In Use | uint32\_t |
| Bytes Allocated | uint32\_t |
| Parent Record Number | uint64\_t |
| Next Attribute Index | uint32\_t |
| Reserved | uint32\_t |
| Record Number | uint64\_t |

The remainder of the file record contains additional tables and data for this record. The "Attributes Offset" field contains the byte offset (from the start of the record) of the beginning of the attribute list for this record.

Attributes have a variable length, but always start with the same sequence.

| Field | Type |
| --- | --- |
| Attribute Type | uint32\_t |

If the "Attribute Type" field contains the value 0xffffffff, this marks the end of the attribute list. Otherwise, the attribute sequence continues with the length of the attribute "record".

| Field | Type |
| --- | --- |
| Attribute Length | uint32\_t |

This length value defines the total length of the attribute record, including the "Attribute Type" and "Attribute Length" fields.

## See Also

### External Links

* [Guide to NTFS](https://web.archive.org/web/20210922203602/https://flatcap.org/linux-ntfs/ntfs/index.html)
* [NTFS Documentation](https://dubeyko.com/development/FileSystems/NTFS/ntfsdoc.pdf), reverse-engineered, originally for the Linux-NTFS project.
* [Cheat sheet](https://www.writeblocked.org/resources/NTFS_CHEAT_SHEETS.pdf)
* [The Linux NTFS project](http://www.linux-ntfs.org/)
* [NTFS-3G Read/Write Drivers For Linux/FreeBSD/BeOS](http://www.ntfs-3g.org/)
* [Linux fs/ntfs tree](http://git.kernel.org/?p=linux/kernel/git/torvalds/linux-2.6.git;a=tree;f=fs/ntfs;hb=HEAD)
* [Apple Open Source NTFS site](http://www.opensource.apple.com/source/ntfs/)
* [libfsntfs library documentation](https://github.com/libyal/libfsntfs/blob/main/documentation/New%20Technologies%20File%20System%20(NTFS).asciidoc#attribute_chains)

Retrieved from "<https://wiki.osdev.org/index.php?title=NTFS&oldid=29844>"
