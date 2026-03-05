---
title: "Monolithic Kernel"
date: "5 October 2021, at 19:09."
---

| [Kernel Designs](Kernels.md "Kernels") |
| --- |
| Models |
| Monolithic Kernel  [Microkernel](Microkernel.md "Microkernel")  [Hybrid Kernel](Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](Exokernel.md "Exokernel")  [Nano/Picokernel](Nanokernel.md "Nanokernel")  [Cache Kernel](Exokernel.md "Exokernel")  [Virtualizing Kernel](Exokernel.md "Exokernel")  [Megalithic Kernel](Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

## Design

|  |
| --- |
| Basic overview of a monolithic kernel. |

A monolithic kernel includes all (or at least, most) of its services in the kernel proper.

This reduces the amount of context switches and messaging involved, making the concept faster than a [Microkernel](Microkernel.md "Microkernel"). On the downside, the amount of code running in kernel space makes the kernel more prone to fatal bugs.

The word "monolithic" by itself means a single piece (mono) that is of or like stone (lithic), however when applied to kernels the exact meaning is more general. Most people[*who?*] consider that a kernel where device drivers and services run as part of the kernel is a monolithic kernel, regardless of whether parts are dynamically loaded "kernel modules" or if everything is a true single unchangeable binary. For this reason, a distinction can be drawn between "monolithic" and "pure monolithic".

Modern versions of Linux are a well-known example of a monolithic kernel - while drivers are shipped as dynamically loaded "kernel modules" they are still loaded into and running in kernel space. Monolithic kernels are common for the 80x86/PC architecture.

Examples of "pure monolithic" kernels are rare for the 80x86/PC architecture (but more common in embedded systems). This is because of the wide variety of devices, hardware and CPU features that may be present within a modern PC - a pure monolithic kernel would need to be far too large or compiled specifically for the computer before use.

In general most OS's aren't "pure monolithic" or "pure micro-kernel", but fall somewhere between these extremes in order to make use of the advantages of both methods.

## Examples

* Linux
* MSDOS, including Windows 9x (95, 98, Me)
* Mac OS <= 8.6
* Most BSDs
* [Xv6](../../Uncategorized/Xv6.md "Xv6")

Retrieved from "<https://wiki.osdev.org/index.php?title=Monolithic_Kernel&oldid=26466>"
