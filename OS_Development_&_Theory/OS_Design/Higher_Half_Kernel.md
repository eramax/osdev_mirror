---
title: "Higher Half Kernel"
date: "8 September 2022, at 12:03."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Higher_Half_Kernel&action=edit) to it. |  |

| [Kernel Designs](Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](Microkernel.md "Microkernel")  [Hybrid Kernel](Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](Exokernel.md "Exokernel")  [Nano/Picokernel](Nanokernel.md "Nanokernel")  [Cache Kernel](Exokernel.md "Exokernel")  [Virtualizing Kernel](Exokernel.md "Exokernel")  [Megalithic Kernel](Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](Modular_Kernel.md "Modular Kernel")  Higher Half Kernel  [64-bit Kernel](Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

It is traditional and generally good to have your kernel mapped in every user process. Linux and many other Unices, for instance, reside at virtual addresses *0xC0000000 – 0xFFFFFFFF* of every address space, leaving the range *0x00000000 – 0xBFFFFFFF* for user code, data, stacks, libraries, etc. Kernels that have such design are said to be "in the higher half" by opposition to kernels that use lowest virtual addresses for themselves, and leave higher addresses for the applications.

In addition, there is some non-x86 ISA (the [MIPS](../../Architecture/MIPS/MIPS_Overview.md "MIPS Overview") [RISC architecture](https://wiki.osdev.org/User:Schol-r-lea/Understanding_RISC_vs_CISC "User:Schol-r-lea/Understanding RISC vs CISC") and [ARM](../../Architecture/ARM/AArch64.md "AArch64")) which partly forces the issue. On MIPS and ARM systems, addresses using the high bit (either bit 31 or bit 63, depending on the system word width) are reserved for use in Supervisor mode, and are exception trapped when in User mode.

Advantages of a higher half kernel are:

* It's easier to set up [VM86](../../Architecture/x86/Virtual_8086_Mode.md "Virtual 8086 Mode") processes since the region below 1 MB is userspace.
* More generally, user applications are not dependent on how much memory is kernel space (your application can be linked to 0x400000 regardless of whether kernel is at *0xC0000000*, *0x80000000* or *0xE0000000* ...), which makes the ABI nicer.
* If your OS is 64-bit, then 32-bit applications will be able to use the full 32-bit address space.
* 'Mnemonic' invalid pointers such as *0xCAFEBABE*, *0xDEADBEEF*, *0xDEADC0DE*, etc. can be used.

## Contents

* [1 Bootloader support](Higher_Half_Kernel.md)
* [2 Initialization](Higher_Half_Kernel.md)
* [3 See Also](Higher_Half_Kernel.md)
  + [3.1 Articles](Higher_Half_Kernel.md)
  + [3.2 Threads](Higher_Half_Kernel.md)

## Bootloader support

To make things easier, some bootloaders natively support higher half kernels, by directly loading and mapping a kernel to the higher half in virtual memory.

* [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT") only supports higher half kernels by design. It has example Hello World kernels written in [C](../../Development_Tools_&_Languages/Languages/C.md "C"), [Pascal](../../Development_Tools_&_Languages/Languages/Pascal.md "Pascal"), [Rust](../../Development_Tools_&_Languages/Languages/Rust.md "Rust") and [Go](../../Development_Tools_&_Languages/Languages/Go.md "Go")
* The [Limine](../../Booting_&_Firmware/Bootloaders/Limine.md "Limine") protocol also only support higher half kernels by design. See [Limine Bare Bones](../../Misc_&_Community/Tutorials/Limine_Bare_Bones.md "Limine Bare Bones") for a tutorial on how to write a simple 64-bit higher half kernel using Limine.

## Initialization

To setup a higher half kernel, you have to map your kernel to the appropriate virtual address. When using a boot protocol which supports higher half kernels directly, such as [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT"), or [Limine](../../Booting_&_Firmware/Bootloaders/Limine.md "Limine"), your kernel will already be properly mapped.

How to do this basically depends on **when** you'd like your kernel to believe it's in the higher end, and **when** you set up paging. Without a boot loader help, you'll need a small trampoline code which runs in lower half, sets up higher half paging and jumps.

## See Also

### Articles

* [Higher Half x86 Bare Bones](../../Misc_&_Community/Tutorials/Higher_Half_x86_Bare_Bones.md "Higher Half x86 Bare Bones")

### Threads

* [I wrote a simple HigherHalf kernel](http://forum.osdev.org/viewtopic.php?t=11160 "topic:11160")

Retrieved from "<https://wiki.osdev.org/index.php?title=Higher_Half_Kernel&oldid=27352>"
