---
title: "Modular Kernel"
date: "7 May 2019, at 17:18."
---

| [Kernel Designs](Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](Microkernel.md "Microkernel")  [Hybrid Kernel](Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](Exokernel.md "Exokernel")  [Nano/Picokernel](Nanokernel.md "Nanokernel")  [Cache Kernel](Exokernel.md "Exokernel")  [Virtualizing Kernel](Exokernel.md "Exokernel")  [Megalithic Kernel](Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](Multikernel.md "Multikernel") |
| Other Concepts |
| Modular Kernel  [Higher Half Kernel](Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

A modular kernel is an attempt to merge the good points of kernel-level drivers and third-party drivers. In a modular kernel, some parts of the system core will be located in independent files called *modules* that can be added to the system at run time. Depending on the content of those modules, the goal can vary such as:

* only loading drivers if a device is actually found
* only load a filesystem if it gets actually requested
* only load the code for a specific (scheduling/security/whatever) policy when it should be evaluated
* etc.

The basic goal remains however the same: keep what is loaded at boot-time minimal while still allowing the kernel to perform more complex functions. The basics of modular kernel are very close to what we find in implementation of *plugins* in applications or *dynamic libraries* in general.

## Contents

* [1 What are some advantages and disadvantages for a Modular Kernel?](#what-are-some-advantages-and-disadvantages-for-a-modular-kernel)
  + [1.1 Advantages](#advantages)
  + [1.2 Disadvantages](#disadvantages)
* [2 What does a Modular Kernel look like ?](#what-does-a-modular-kernel-look-like)
* [3 How can such a system boot in first place ?](#how-can-such-a-system-boot-in-first-place)
* [4 See Also](#see-also)
  + [4.1 Forum Threads](#forum-threads)

## What are some advantages and disadvantages for a Modular Kernel?

### Advantages

* The kernel doesn't have to load everything at boot time; it can be expanded as needed. This can decrease boot time, as some drivers won't be loaded unless the hardware they run is used (NOTE: This boot time decrease can be negligible depending on what drivers are modules, how they're loaded, etc.)
* The core kernel isn't as big
* If you need a new module, you don't have to recompile.

### Disadvantages

* It may lose stability. If there is a module that does something bad, the kernel can crash, as modules should have full permissions.
* ...and therefore security is compromised. A module can do anything, so one could easily write an evil module to crash things. (Some OSs, like [Linux](https://en.wikipedia.org/wiki/Linux), only allow modules to be loaded by the root user.)
* Coding can be more difficult, as the module cannot reference kernel procedures without kernel symbols.

## What does a Modular Kernel look like ?

There are several components that can be identified in virtually every modular kernel:

The core
:   This is the collection of features in the kernel that are absolutely mandatory regardless of whether you have modules or not.

The modules loader
:   This is a part of the system that will be responsible of preparing a module file so that it can be used as if it was a part of the core itself.

The kernel symbols table
:   This contains additional information about the core and loaded modules that the module loader needs in order to *link* a new module to the existing kernel.

The dependencies tracking
:   As soon as you want to *unload* some module, you'll have to know whether you can do it or not. Especially, if a module *X* has requested symbols from module *Z*, trying to unload *Z* while *X* is present in the system is likely to cause havoc.

Modules
:   Every part of the system you might want (or don't want) to have.

## How can such a system boot in first place ?

Modularization must be done within certain limits if you still want your system to boot. Pushing *all* filesystem and device drivers (including the boot device driver) into modules will likely make the boot time more complicated. The following solutions can, however, be used:

* The kernel is provided with an extremely simple [filesystem](../Filesystems/File_Systems.md "File Systems") (e.g. SCO's [BFS](../../Uncategorized/BFS.md "BFS")) driver and that filesystem contains modules to access the rest of system storage (e.g. module for ATA, SCSI, EXT2FS, [ReiserFS](../../Uncategorized/ReiserFS.md "ReiserFS"), FAT, NTFS ...).
* The kernel comes with a built-in native file system driver with other storage modules, and primary configuration files should be stored using that native filesystem. This was the approach followed by Linux, and when some people decided to use [reiser](../../Uncategorized/ReiserFS.md "ReiserFS") everywhere, ext2-fs only kernels started having trouble on some machines.
* The bootloader knows it should not only load the *kernel* but also a collection of pre-configured modules so the kernel only needs to check and initialize pre-loaded modules to access other modules and primary configuration files. This means that your bootloader acts as an OS of its own, such as [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB").

In this case, ramdisk drivers and dedicated boot partitions/reserved sectors will be your friends.

## See Also

### Forum Threads

* [Design of a basic module loader](http://forum.osdev.org/viewtopic.php?t=10031 "topic:10031")
* [Calling a function knowing its name](http://forum.osdev.org/viewtopic.php?t=9921 "topic:9921")
* [Ideas for IPC](http://forum.osdev.org/viewtopic.php?t=9827 "topic:9827")
* [Coff i386 relocations](http://forum.osdev.org/viewtopic.php?t=9742 "topic:9742")
* [Device Drivers Interface](http://forum.osdev.org/viewtopic.php?t=9713 "topic:9713")
* [Loading Drivers into Kernel](http://forum.osdev.org/viewtopic.php?t=9437 "topic:9437")
* [Design & Implementation of Extensible OS](http://forum.osdev.org/viewtopic.php?t=9408 "topic:9408")

Retrieved from "<https://wiki.osdev.org/index.php?title=Modular_Kernel&oldid=23607>"
