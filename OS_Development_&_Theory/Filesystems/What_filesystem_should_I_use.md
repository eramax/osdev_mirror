---
title: "File Systems"
date: "19 December 2025, at 21:49."
---

|  |
| --- |
| This article's **tone or style** may not reflect the encyclopedic tone used throughout the wiki. See [Wikipedia's article on tone](https://en.wikipedia.org/wiki/Wikipedia:Writing_better_articles#Tone) for suggestions. |

| Filesystems |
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

File systems are the operating system's method of ordering data on persistent storage devices like disks. They provide an abstracted interface to access data on these devices in such a way that it can be read or modified efficiently. Which file system is convenient depends on the target application of the operating system. For example, Windows uses the FAT32 or NTFS file system. If a disk has a large capacity, FAT32 is inconvenient, because the FAT system was designed considering the smaller disks available at that time. At the same time, an NTFS file system is not convenient on a tiny disk, because it was designed to work with large volumes of data - there would be excessive overhead when using devices such as a 1.44 MB floppy disk.

For details on specific filesystems, browse [this list](Filesystems_1.md "Category:Filesystems") of filesystems.

## Contents

* [1 File System Theory](What_filesystem_should_I_use.md)
  + [1.1 Indexing Methods](What_filesystem_should_I_use.md)
    - [1.1.1 inodes](What_filesystem_should_I_use.md)
    - [1.1.2 FAT](What_filesystem_should_I_use.md)
* [2 Workings of File Systems](What_filesystem_should_I_use.md)
  + [2.1 Allocation Table](What_filesystem_should_I_use.md)
  + [2.2 Separate file and system areas](What_filesystem_should_I_use.md)
  + [2.3 Other methods](What_filesystem_should_I_use.md)
* [3 Network File Systems](What_filesystem_should_I_use.md)
* [4 File systems for OSDevers](What_filesystem_should_I_use.md)
  + [4.1 "Beginners" filesystems](What_filesystem_should_I_use.md)
  + [4.2 Rolling your own](What_filesystem_should_I_use.md)
    - [4.2.1 Guidelines if you do decide to roll your own](What_filesystem_should_I_use.md)
  + [4.3 Expert filesystems](What_filesystem_should_I_use.md)
* [5 See Also](What_filesystem_should_I_use.md)
  + [5.1 External links](What_filesystem_should_I_use.md)

## File System Theory

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

A filesystem provides a generalized structure over persistent storage, allowing the low-level structure of the devices (e.g., disk, tape, flash memory storage) to be abstracted away. Generally speaking, the goal of a filesystem is allowing logical groups of data to be organized into *files*, which can be manipulated as a unit. In order to do this, the filesystem must provide some sort of index of the locations of files in the actual secondary storage. The fundamental operations of any filesystem are:

* Tracking the available storage space
* Tracking which block or blocks of data belong to which files
* Creating new files
* Reading data from existing files into memory
* Updating the data in the files
* Deleting existing files

(Perceptive readers will note that the last four operations - Create, Read, Update, and Delete, or CRUD - are also applicable to many other data structures, and are fundamental to databases as well as filesystems.)

Additionally, there are other features which go along with a practical filesystem:

* Assigning human-readable names to files, and renaming files after creation
* Allowing files to be divided among non-contiguous blocks in storage, and tracking the parts of files even when they are *fragmented* across the medium
* Providing some form of hierarchical structure, allowing the files to be divided into *directories* or *folders*
* Buffering reading and writing to reduce the number of actual operation on the physical medium
* Caching frequently accessed files or parts of files to speed up access
* Allowing files to be marked as "read-only" to prevent unintentional corruption of critical data
* Providing a mechanism for preventing unauthorized access to a user's files

Additional features may be found on some filesystems as well, such as automatic encryption, or journalling of read/write activity.

### Indexing Methods

There are several methods of indexing the contents of files, with the most commonly used being *i-nodes* and *File Allocation Tables*.

#### inodes

inodes (information nodes) are a crucial design element in most Unix file systems: Each file is made of data blocks (the sectors that contains your raw data bits), index blocks (containing pointers to data blocks so that you know which sector is the nth in the sequence), and one inode block.

The inode is the root of the index blocks, and can also be the sole index block if the file is small enough. Moreover, as Unix file systems support hard links (the same file may appear several times in the directory tree), inodes are a natural place to store Metadata such as file size, owner, creation/access/modification times, locks, etc.

#### FAT

The File Allocation Table ([FAT](FAT.md "FAT")) is the primary indexing mechanism for MS-DOS and its descendants. There are several variants on FAT, but the general design is to have a table (actually a pair of tables, one serving as a backup for the first in case it is corrupted) which holds a list of blocks of a given size, which map to the whole capacity of the disk.

## Workings of File Systems

There are several common approaches to storing disk information. However, in comparison to [memory management](../Memory_Management/Memory_Management.md "Memory Management"), there are some key differences in managing disk media:

* Data can only be written in fixed size chunks (commonly called "blocks" or "sectors").
* For HDDs, access times are different for different physical locations on the disk. Seeking usually incurs a high cost.
* For SSDs, the duration of I/O operations depends on the number of disk requests only (i.e. reading 10 sectors in one access is faster than reading 5 sectors twice); any latency differences are mostly invisible to software.
* Data throughput is very small compared to RAM.
* Data commonly has to be maintained.

Hence some file systems have specialized structures, algorithms, or combinations thereof to improve speed ratings.

### Allocation Table

The allocation table is comparable to the bitmap approach. However instead of just having a field free or occupied, it may contain other information. Advantage is that the use of this structure is simple, Disadvantage is that this approach is relatively slow, and a separate set of data is needed to define the which sections are used, and in which order.
[FAT](FAT.md "FAT") for example, combines a linked list and an allocation table in the same structure.

### Separate file and system areas

Some filesystems keep metadata and actual contents in separate areas on the disk. This makes specific sorts of data easy to find, as well as allowing for a special "free" area. Downside is that you have to keep track of the boundary or boundaries between these areas, as the usage can differ and the disk has to adapt for that (big files: more data, less metadata; small files: less data, more metadata).
This method is used prominently in [SFS](../../Uncategorized/SFS.md "SFS").

### Other methods

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

## Network File Systems

All these file systems are a way to create a large, distributed storage system from a collection of "back end" systems. That means you cannot (for instance) format a disk in "NFS" but you instead mount a "virtual" NFS partition that will reflect what's on another machine. Note that a new generation of file systems is under heavy research, basing on latest P2P, cryptography and error correction techniques (such as the Ocean Store Project or Archival Intermemory.)

For details on various network file systems [look here](Network_Filesystems.md "Category:Network Filesystems")

## File systems for OSDevers

While you could pick <insert favorite filesystem here> as your OS main filesystem, you might want to consider all options. Commonly, you'll want to have a filesystem that is operational very quickly so that you can concentrate on the rest before implementing a "real filesystem"

### "Beginners" filesystems

There are only five filesystems that are both relatively easy to implement and worth to consider. There is no general recommendation as the choice depends largely on style and OS design. Instead you can read the comparison and make your own educated decision.

**[USTAR](../../Uncategorized/USTAR.md "USTAR")**

* `+` Of these beginner "filesystems", this is the simplest by far to implement
* `+` Incredibly simple: a sector with metadata followed by data sectors
* `+` Widely used: utilities to create tar images are available for every mainstream OS and many minor ones
* `+` Supports special files (like devices and symlinks)
* `+` Supports Unix permissions
* `-` Not a filesystem in the common understanding of the term
* `-` Generally read-only, was never designed for in-place modifications
* `-` No support for fragmentation
* `-` No standard partition type for it (not that you should even consider using USTAR as a disk partition format)
* `-` Not actually the format used for ramdisks by things like Linux - that's CPIO

**RAMFS/TMPFS**

* `+` High flexibility of implementation
* `+` Fast
* `+` Will allow you to test out your VFS API without having to rely on filesystem specifics
* `+` \*Highly\* recommended as a starter filesystem to avoid morphing your VFS interface around a specific filesystem
* `+` Ideal to unpack a [USTAR](../../Uncategorized/USTAR.md "USTAR") or [CPIO](https://wiki.osdev.org/index.php?title=CPIO&action=edit&redlink=1 "CPIO (page does not exist)") [initrd](Initrd.md "Initrd") image into
* `-` Changes are, obviously, not persistent, and only in memory, to be wiped after a reboot

**[FAT](FAT.md "FAT")**

* `+` Can be read and written by virtually all OSes
* `+` The "standard" for floppies
* `+` Relatively easy to implement
* `-` Part of it involving long filenames and compatibility is [patented by Microsoft](http://en.swpat.org/wiki/Microsoft_FAT_patents)
* `-` Large overhead
* `-` No support for large (>4 GB) files
* `-` No support for Unix permissions

**[Ext2](Ext2.md "Ext2")**

* `+` Supports large files (with an extension)
* `+` Supports Unix permissions
* `+` Can be put on floppies
* `+` Can be read and written from Linux
* `-` Can not natively be read and written from Windows (but [drivers](http://www.fs-driver.org/) are available)
* `-` Very large overhead
* `-` Of these beginner filesystems, this is the most complex

**[BMFS](../../Uncategorized/BMFS.md "BMFS")**

* `+` Supports large files
* `+` Implementation Available as static library
* `+` Comes with utility program for creating disk images on Linux and Windows
* `+` Comes with FUSE bindings, allowing it to be mounted on Linux systems
* `+` Contains source code documentation
* `-` Does not support fragmentation
* `-` Less control over the source code

**[ISO 9660](ISO_9660.md "ISO 9660")**
The defined standard for CDs. If you boot from CD then this is the way to go. If not, avoid making it your first filesystem.

### Rolling your own

There are many kinds of filesystems, from the well-known to the more obscure. Designing a unique one is a great challenge for any hobbyist OS developer. Many start by recreating [FAT](FAT.md "FAT")-like filesystems because it tends to be the first idea that comes to mind when thinking about how to organize files. While this approach is simple and familiar, there is real value in pushing beyond it. Rather than settling for another variation of what's already been done, this is an opportunity to explore new ideas, solve problems in original ways, and create something that truly fits the goals of your OS. Investigate all the possibilities before deciding to roll your own, try to think beyond the common perceptions of how operating systems store files.

If despite of this warning you decide to create your own file system, then you should start that by implementing a [FUSE](../../Uncategorized/FUSE.md "FUSE") driver for it. This gives the advantage that you can mount your file system image as any other storage device, and you can lists its contents, create new files and directories etc. with standard tools. FUSE is available for Linux, macOS and Windows as well.

#### Guidelines if you do decide to roll your own

* Consider carefully what it will be used for.
* Use a program to figure out the layout (e.g. a spreadsheet). The basic areas needed are:
  + Bootsector. This is essential for booting on some systems such as BIOS-x86 and Atari ST, unnecessary for others such as UEFI and OpenFirmware. Even if you don't intend to boot on systems which require it, reserving the first sector will allow your OS to be ported to them at a later time. Note that reserving space for a MBR-like partition table is needed to allow the filesystem to work in "logical partitions".
  + Partition metadata. This could fit into the first sector with the boot code, or be a separate group of sectors at a specific location. (FAT puts it in the first sector, calling it the FAT parameter block. ext\* use a separate location, calling it the superblock.) At a minimum, this should contain the filesystem size, location of the file table, and a version number. Leave plenty of reserved space for features you don't think of. If you put it in the first sector, don't forget to leave space for a jmp instruction, the boot code, and a partition table!
  + File table. Don't think of this as just a simple table containing a list of files and their locations. One idea is, instead of storing files, the system would store file parts, and the file table would list the parts in each file. This would be useful for saving space if many files on the disk are the same or similar (for example, license agreements).
  + Data area. Files will be stored here.
* Create a program to read and write disk images with your filesystem. Parts of this will be portable into the filesystem driver.
* It is strongly recommended to create a [FUSE](../../Uncategorized/FUSE.md "FUSE") driver for your file system.
* Implement the common API of the file system and integrate it into the OS, for example as a kernel module.

### Expert filesystems

Once you have a beginner's file system under your belt you might want support for more advanced ones. Here are some:

* [NTFS](NTFS.md "NTFS") - (Windows) New Technologies File System. It's hard to find documentation. Try [Apple NTFS (open source)](http://www.opensource.apple.com/source/ntfs/).
* Btrfs - B-tree file system. It's a Linux file system with features such as copy-on-write and transparent compression.

## See Also

* [I use a Custom Filesystem - What Bootloader Solution is right for me?](../../Booting_&_Firmware/Bootloaders/I_use_a_Custom_Filesystem_-_What_Bootloader_Solution_is_right_for_me.md "I use a Custom Filesystem - What Bootloader Solution is right for me?")

### External links

* [50 years in filesystems](https://blog.koehntopp.info/2023/05/05/50-years-in-filesystems-1974.html) - an approachable account of the history of file systems. Includes, among other information, some real-world examples of heuristics one can use to avoid fragmentation.

Retrieved from "<https://wiki.osdev.org/index.php?title=File_Systems&oldid=29795#File_systems_for_OSDevers>"
