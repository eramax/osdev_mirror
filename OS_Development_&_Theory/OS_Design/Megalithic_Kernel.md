---
title: "Megalithic Kernel"
date: "12 December 2022, at 04:08."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Megalithic_Kernel&action=edit) to it. |  |

| [Kernel Designs](Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](Microkernel.md "Microkernel")  [Hybrid Kernel](Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](Exokernel.md "Exokernel")  [Nano/Picokernel](Nanokernel.md "Nanokernel")  [Cache Kernel](Exokernel.md "Exokernel")  [Virtualizing Kernel](Exokernel.md "Exokernel")  Megalithic Kernel  [Multikernel](Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

A **Megalithic Kernel**, or *Megakernel*, is a kernel designed to only run binaries in kernel mode. This is in contrast to a usual monolithic kernel or microkernel, which are typically designed to handle multiple user-mode processes. Megalithic kernels are simpler in design. They often need not support task switching for processes or virtual memory, and often are just a single monolithic binary, simplifying linking. Because Megalithic kernels are limited in the range of binaries that they can run, they are often not as satisfying as other types of kernels to develop except for very specific purposes.

Megalithic kernels may employ a variety of strategies to get around the perceived limitations of never running a user process. Some megalithic kernels may compile all application code into the kernel, but this is generally not convenient. The kernel would need to be recompiled any time a new application is installed, removed, or otherwise altered.

Retrieved from "<https://wiki.osdev.org/index.php?title=Megalithic_Kernel&oldid=27517>"
