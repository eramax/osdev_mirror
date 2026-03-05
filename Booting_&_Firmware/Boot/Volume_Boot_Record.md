---
title: "Volume Boot Record"
date: "13 November 2015, at 12:17."
---

## Contents

* [1 VBR](Volume_Boot_Record.md)
  + [1.1 Introduction](Volume_Boot_Record.md)
  + [1.2 Implementations](Volume_Boot_Record.md)
* [2 See also](Volume_Boot_Record.md)
  + [2.1 Booting](Volume_Boot_Record.md)

## VBR

### Introduction

A **Volume Boot Record** (**VBR**) is the first sector of a partition (unlike [MBR](../../Uncategorized/MBR.md "MBR") which is the first sector of a hard disk). A VBR (just like a MBR) also contains some code and data, but it's far less standard. Instead of a [Partition Table](../../Uncategorized/Partition_Table.md "Partition Table") it usually holds some file system information, like the  [BIOS Parameter Block](../../OS_Development_&_Theory/Filesystems/FAT.md "FAT") (although it's not needed nowadays, many OS's have kept it for compatibility). The code is always OS specific, but in common all versions function the same: locate the kernel on the partition, load and execute it. A really good example of a VBR is the original *DOS bootsector*, which knew [FAT](../../OS_Development_&_Theory/Filesystems/FAT.md "FAT") and loaded IO.SYS and MSDOS.SYS from the root directory.

### Implementations

This is file system specific, but the usual is a JMP followed by FS info.

## See also

### Booting

* [MBR](../../Uncategorized/MBR.md "MBR")
* [Boot Sequence](Boot_Sequence.md "Boot Sequence")

Retrieved from "<https://wiki.osdev.org/index.php?title=Volume_Boot_Record&oldid=18540>"
