---
title: "Limine"
date: "2 September 2025, at 13:37."
---

**Limine** is an advanced, portable, multiprotocol bootloader, with support for Linux, the [native Limine boot protocol](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones"), and [multiboot1 and 2](../Boot/Multiboot.md "Multiboot").

## Contents

* [1 History](#history)
* [2 Supported protocols and filesystems](#supported-protocols-and-filesystems)
* [3 Supported Architectures](#supported-architectures)
* [4 How to use Limine with your kernel](#how-to-use-limine-with-your-kernel)
* [5 See Also](#see-also)
  + [5.1 Articles](#articles)
* [6 External Links](#external-links)

## History

Limine was created as the reference implementation for the **stivale** boot protocols. The protocols were conceived as a response to the shortcomings of [Multiboot](../Boot/Multiboot.md "Multiboot"). As of Limine 3.x, a new boot protocol, simply called the [Limine boot protocol](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones") was introduced to supersede stivale 1 and 2. As of Limine 4.x, support for the legacy stivale protocols has been dropped.

It originally only supported x86 [BIOS](../Firmware/BIOS.md "BIOS") and the stivale1 protocol, but it was later expanded to also support [UEFI](../Firmware/UEFI.md "UEFI"), the Linux and [multiboot](../Boot/Multiboot.md "Multiboot") protocols, and other architectures such as aarch64.

## Supported protocols and filesystems

As mentioned above, Limine supports the [Limine](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones") boot protocol, alongside Linux's own boot protocol (which means one can boot Linux fully using Limine), multiboot 1 and 2 (allowing it to boot a vast catalogue of hobby OSes and more), and chainloading to allow to indirectly boot unsupported operating systems such as Microsoft Windows.

It supports the [FAT12/16/32](../../OS_Development_&_Theory/Filesystems/FAT.md "FAT") and [ISO 9660](../../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660") (used by optical media and hybrid ISO images) filesystems.

## Supported Architectures

Currently Limine supports [X86](../../Architecture/x86/X86.md "X86"), [X86-64](../../Architecture/x86/X86-64.md "X86-64"), [aarch64](../../Architecture/ARM/AArch64.md "AArch64") (64 bit [ARM](../../Architecture/ARM/ARM.md "ARM")), and riscv64 (64 bit [RISC-V](../../Architecture/RISC-V/RISC-V.md "RISC-V")). X86 system support is targeted for Pentium Pro (i686) class machines as the minimum.

## How to use Limine with your kernel

The [Limine Bare Bones](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones") article contains a basic tutorial on how to use Limine and its protocol. Furthermore, a Git repository containing a simple example template for a 64-bit kernel loaded using Limine can be found in the external links section.

## See Also

### Articles

* [Limine Bare Bones](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones")

## External Links

* [Barebones kernel template using Limine in C.](https://codeberg.org/Limine/limine-c-template)
* [Limine source code on Codeberg.](https://codeberg.org/Limine/Limine)
* [Limine boot protocol specification.](https://codeberg.org/Limine/limine-protocol/src/branch/trunk/PROTOCOL.md)

Retrieved from "<https://wiki.osdev.org/index.php?title=Limine&oldid=29640>"
