---
title: "Roll Your Own Filesystem"
date: "3 June 2022, at 10:30."
---

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

| Difficulty level |
| --- |
| [Difficulty 4.png](../../Uncategorized/Difficulty_4.png.md) Master |

|  |  |
| --- | --- |
| [You shouldn't do this!](../../Uncategorized/LFHSDevsHSHubHSPortIncorrect.gif.md "You shouldn't do this!") This page or section is [unconventional](../../Uncategorized/Inadvisable.md "Category:Inadvisable"). You shouldn't do this. |  |

## Contents

* [1 Introduction](Roll_Your_Own_Filesystem.md)
* [2 Use FUSE](Roll_Your_Own_Filesystem.md)
* [3 Avoiding FAT](Roll_Your_Own_Filesystem.md)
  + [3.1 Dos](Roll_Your_Own_Filesystem.md)
  + [3.2 Don'ts](Roll_Your_Own_Filesystem.md)
* [4 Booting from your filesystem](Roll_Your_Own_Filesystem.md)

## Introduction

**Please note that rolling your own filesystem IS NOT RECOMMENDED**. You're likely to make it a FAT style filesystem, and please, we don't need another one of those. However, for those of you who wish to defy convention, then we need to stop you making another FAT for sanity's sake. So here is a tutorial on how to avoid a FAT (of course, the design is up to you, so we can't give you a *complete* tutorial on how to make it).

## Use FUSE

The best practice for a new file system is to start with a [FUSE](../../Uncategorized/FUSE.md "FUSE") driver. This is a simple user space application running on your build machine that allows mounting partition images of your file system. With that, you can easily create files and directories in the image, and later you can re-use significant parts of the code in your kernel when you'll write your native FS implementation. It is much preferable than writing your own image creator.

## Avoiding FAT

So how do you avoid a FAT? It all comes down to recognizing a FAT and punching yourself if your FS matches the description.

### Dos

* Use trees
* *others?*

### Don'ts

* Use a File Allocation Table
* *others?*

## Booting from your filesystem

You have 4 options here. Here are your options, in order of difficulty (and reward)

* Don't boot from it. Use a dedicated boot partition (like [EFI System Partition](../../Uncategorized/EFI_System_Partition.md "EFI System Partition")) and your FS as the root.
* Use [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT") which can load an initial ramdisk from any file system.
* [Roll your own bootloader](../../Booting_&_Firmware/Bootloaders/Rolling_Your_Own_Bootloader.md "Rolling Your Own Bootloader")
* Use [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") by [Writing a GRUB Module](../../Booting_&_Firmware/Bootloaders/Writing_GRUB_Modules.md "Writing GRUB Modules"). You didn't expect GRUB to by pshycic and magically code itself, did you?

Retrieved from "<https://wiki.osdev.org/index.php?title=Roll_Your_Own_Filesystem&oldid=27137>"
