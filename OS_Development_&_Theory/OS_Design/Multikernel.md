---
title: "Multikernel"
date: "14 March 2025, at 19:26."
---

| [Kernel Designs](Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](Microkernel.md "Microkernel")  [Hybrid Kernel](Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](Exokernel.md "Exokernel")  [Nano/Picokernel](Nanokernel.md "Nanokernel")  [Cache Kernel](Exokernel.md "Exokernel")  [Virtualizing Kernel](Exokernel.md "Exokernel")  [Megalithic Kernel](Megalithic_Kernel.md "Megalithic Kernel")  Multikernel |
| Other Concepts |
| [Modular Kernel](Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

A multikernel treats a multi-core system as a distributed system, where each core runs a separate instance of the kernel. Each task is local to a single core. Inter-core communication is achieved with message passing. No memory is shared between each kernel (except for the purpose of message passing, as with other devices).

The kernels on each core do not have to be identical: each kernel can be specialized for a specific task.

Multikernels are particularly suitable for systems with multiple incompatible cores, e.g. due to different feature sets (for example, a RISC-V system with one set of cores having 128-bit vectors and another set having 512-bit vectors).

In theory, a multikernel-based system should scale wider more naturally since parallel applications do not share memory and instead rely on message passing, removing reliance on a single system with shared memory.

## See also

* [Barrelfish](https://barrelfish.org/), a discontinued research OS
* ["The Multikernel: A new OS architecture for scalable multicore systems"](https://www.sigops.org/s/conferences/sosp/2009/papers/baumann-sosp09.pdf)

## References

* The [SG2380](https://raw.githubusercontent.com/milkv-oasis/oasis-files/refs/heads/main/sg2380/SG2380%20Product%20Brief%20V1.4.pdf) has 12+4 P670 and 4 X280 cores. The P670 and X280 have a very similar feature set but incompatible vector widths, making transparent scheduling of tasks between the two core sets impossible.

Retrieved from "<https://wiki.osdev.org/index.php?title=Multikernel&oldid=29437>"
