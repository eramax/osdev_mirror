---
title: "Bootloader"
date: "9 July 2023, at 19:00."
---

A bootloader is a program written to load a more complex [kernel](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels"). Implementation details are gathered in [Rolling Your Own Bootloader](Rolling_Your_Own_Bootloader.md "Rolling Your Own Bootloader")

## Contents

* [1 What does a boot loader do](#what-does-a-boot-loader-do)
  + [1.1 Loading your kernel](#loading-your-kernel)
  + [1.2 Giving the kernel its information](#giving-the-kernel-its-information)
  + [1.3 Establishing an environment](#establishing-an-environment)
* [2 Bootloader design](#bootloader-design)
  + [2.1 Single Stage Bootloader](#single-stage-bootloader)
  + [2.2 Two-Stage Bootloader](#two-stage-bootloader)
  + [2.3 Mixed Bootloader](#mixed-bootloader)
* [3 Booting multiple OSes](#booting-multiple-oses)
* [4 See Also](#see-also)
  + [4.1 Articles](#articles)
  + [4.2 Threads](#threads)
  + [4.3 External Links](#external-links)

## What does a boot loader do

The boot loader ultimately has to:

* Bring the kernel (and all the kernel needs to bootstrap) into memory
* Provide the kernel with the information it needs to work correctly
* Switch to an environment that the kernel will like
* Transfer control to the kernel

On the x86, the boot loader runs in [Real Mode](../../Architecture/x86/Real_Mode.md "Real Mode"). Consequently it has easy access to BIOS resources and functions. Therefore it's a good place to perform memory map detection, detection of available video modes, loading of additional files, etc. The boot loader will collect this information and present it in a way the kernel will be able to understand.

### Loading your kernel

The bits of your kernel are somewhere on some disk (presumably the booting disk, but this is not mandatory). Question is: where on the disk? Is it a regular file on a [FAT-formatted](../../OS_Development_&_Theory/Filesystems/FAT.md "FAT") partition? Is it a collection of consecutive sectors in the "reserved area" of the FAT file system (in which case you may need a dedicated tool to format the disk and install the kernel on it)? Or is the disk / partition simply left unformatted and the kernel pasted directly with a disk image tool?

All the above options are possible. Maybe the one I'd choose myself would be to reserve enough space on a FAT file system to store the list of sectors used by the kernel file. The field reserved sectors in the BPB is a perfect place for this. The "advantage" of being fully-FAT is that you don't need to re-write the bootsector every time you rewrite the kernel.

What needs to be loaded mainly depends on what's in your kernel. Linux, for instance, requires an additional 'initrd' file that will contain the 'initialization process' (as user level). If your kernel is modular and if Filesystems are understood by some modules, you need to load the modules along with the kernel. Same goes for 'microkernel services' like disk/files/memory services, etc.

### Giving the kernel its information

Some kernels require some extra information to run. For example, you'll need to tell Linux the root partition to start from. Pretty useful information to have is a map of the address space - effectively a map of where physical memory is and where it's not. Other popular queries regard video modes.

In general, anything that involves a BIOS call is easier to do in [Real Mode](../../Architecture/x86/Real_Mode.md "Real Mode"), so better do them while in real mode than trying to come back to real mode for a trip later.

### Establishing an environment

Most kernels require protected mode. For these kernels you'll have to

* Enable [A20](../../Architecture/x86/A20_Line.md "A20 Line")
* Load a [GDT](../../OS_Development_&_Theory/Memory_Management/GDT.md "GDT")
* Enter [Protected mode](../../Architecture/x86/Protected_mode.md "Protected mode")

before giving control to the kernel.

It's common for the loader to keep interrupts disabled (the kernel will enable them later when an IDT is properly set up).

*Note: take time to think about whether or not you'll enable paging here. Keep in mind that debugging paging initialization code without the help of exception handlers may quickly become a nightmare!*

## Bootloader design

Virtually any bootloader follows a common design.

### Single Stage Bootloader

A single stage bootloader consists of a single file that is loaded entirely by the BIOS. This image then performs the steps described above to start the kernel.
However, on the x86 you are usually limited to 512 bytes for a first stage (An exception is no-emulation [El-Torito](El-Torito.md "El-Torito")), which is not much. Also, a lot of this size may be dedicated to bios structures and [FAT](../../OS_Development_&_Theory/Filesystems/FAT.md "FAT") headers, which leaves even less space to work with

### Two-Stage Bootloader

A two-stage bootloader actually consists of two bootloaders after each other. The first being small with the sole purpose of loading the second one. The second one can then contain all the code needed for loading the kernel. [GRUB](GRUB.md "GRUB") uses two (or arguably, three) stages.

### Mixed Bootloader

Another way to avoid the 512-byte barrier is to split the bootloader in two parts, where the first half (512 bytes) can load the rest. This can be achieved by inserting a '512-bytes' break in the ASM code, making sure the rest of the loader is put after the bootsector.

## Booting multiple OSes

The easiest way to boot another OS is a mechanism called chainloading. Windows stores something akin to a second-stage bootloader in the boot sector of the partition it was installed in. When installing Linux, writing e.g. LILO or GRUB to the partition boot sector instead of the MBR is also an option. Now, the thing your MBR bootsector can do is to relocate itself (copying from 0x0000:0x7c00 to, traditionally, 0x0060:0x0000), parse the partition table, display some kind of menu and let the user choose which partition to boot from. Then, your (relocated) MBR bootsector would load that partition boot sector to 0x0000:0x7c00, and jump there. The partition boot sector would be none the wiser that there already was a bootsector loaded before, and could actually load yet another bootsector - which is why it's called chainloading.

You see that with displaying a menu in some intelligible way and accepting keystrokes, such a multi-option bootloader can get quite complex rather quickly. We didn't even touch the subject of booting from extended partitions, which would require sequentially reading and parsing multiple extended partition tables before printing the menu.

Taken to the extreme, bootmanagers like that can become as complex as a simple OS, [GRUB](GRUB.md "GRUB") being a good example: It offers reading from various filesystems, booting [Multiboot](../Boot/Multiboot.md "Multiboot") kernels, chainloading, loading [initrd](../../OS_Development_&_Theory/Filesystems/Initrd.md "Initrd") ramdisks etc. etc.

## See Also

### Articles

* [BootProg](../Boot/BootProg.md "BootProg") is able to load COM/MZ programs from a FAT12/16/32-formatted media
* [Bootf](../Boot/Bootf.md "Bootf") is a small FAT12 floppy bootloader for protected mode OS images
* [Gujin](../../Uncategorized/Gujin.md "Gujin") is a GPLed bootloader for the PC
* [GRUB](GRUB.md "GRUB") is a huge, bloated Grand Unified Bootloader, used by many OSes
* [BOOTBOOT](BOOTBOOT.md "BOOTBOOT") for booting 64 bit kernels on BIOS, UEFI, El Torito CDROM etc.
* [Limine](Limine.md "Limine") is a bootloader capable of natively booting 64-bit kernels and Linux
* [SysLinux](SysLinux.md "SysLinux") is the Linux kernel loader
* [Rolling Your Own Bootloader](Rolling_Your_Own_Bootloader.md "Rolling Your Own Bootloader")

### Threads

### External Links

* [Writing Hello World Bootloader](http://viralpatel.net/taj/tutorial/hello_world_bootloader.php) ([Cached version](http://web.archive.org/web/20140729084135/http://viralpatel.net/taj/tutorial/hello_world_bootloader.php))
* ["Writing a Bootloader from Scratch"](http://www.cs.cmu.edu/~410-s07/p4/p4-boot.pdf) from Carnegie Mellon Computer Science Department

Retrieved from "<https://wiki.osdev.org/index.php?title=Bootloader&oldid=28044>"
