---
title: "Internal Kernel Debugger"
date: "22 August 2025, at 00:03."
---

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

An Internal Kernel Debugger (which will be referred to as the IKD from now on) is an inbuilt equivalent to GDB or any other debugger but is inbuilt into your kernel, or some other part of your OS.

## Contents

* [1 Preexisting Tools](Internal_Kernel_Debugger.md)
  + [1.1 Minidbg](Internal_Kernel_Debugger.md)
* [2 Making Your Own IKD](Internal_Kernel_Debugger.md)
  + [2.1 What Does an IKD Do?](Internal_Kernel_Debugger.md)

## Preexisting Tools

### Minidbg

[Minidbg](https://gitlab.com/bztsrc/minidbg) is a “minimal, easy to integrate, multiplatform ANSI C debugger with serial interface” which works with AARCH64 and X86\_64 devices. Minidbg can be easily implemented into a kernel with very little time or effort to actually implement it. It does not have any dependencies other than the assembler you use, and the architecture you target. It it also licensed under a permissive license.

## Making Your Own IKD

If you wish to develop your own IKD, you will first need to have some form of input; this could be via a PS/2 keyboard or a serial port. The method does not matter as long as it works. The next thing you need to know is when to trigger the IKD. Possible methods to trigger the IKD could be CPU exceptions, serial interrupts, or anything else.

### What Does an IKD Do?

The IKD can dump memory, dump registers, and read most critical parts of the system such as the GDT, IDT, kernel heap allocation info (whats allocated, and such, its VMM stuff, and others), the PMM, VMM, and so on, it should be able to dump anything and everything, including ACPI tables.

Retrieved from "<https://wiki.osdev.org/index.php?title=Internal_Kernel_Debugger&oldid=29625>"
