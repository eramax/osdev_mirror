---
title: "Advanced Interrupt Architecture"
date: "1 November 2025, at 19:33."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Advanced_Interrupt_Architecture&action=edit) to it. |  |

The **Advanced Interrupt Architecture** (AIA) is a specification for handling interrupts on RISC-V platforms. It is more advanced than the [PLIC](../../Uncategorized/PLIC.md "PLIC"), supporting features such as [MSI](Message_Signaled_Interrupts.md "Message Signaled Interrupts") which are unsupported by PLIC.

## Contents

* [1 CSRs](Advanced_Interrupt_Architecture.md)
  + [1.1 Machine-Level Window to Indirectly Accessed Registers](Advanced_Interrupt_Architecture.md)
  + [1.2 Supervisor-Level Window to Indirectly Accessed Registers](Advanced_Interrupt_Architecture.md)
  + [1.3 Supervisor-Level Interrupts](Advanced_Interrupt_Architecture.md)
* [2 APLIC (Advanced Platform-Level Interrupt Controller)](Advanced_Interrupt_Architecture.md)
* [3 IMSIC (Incoming Message-Signaled Interrupt Controller)](Advanced_Interrupt_Architecture.md)
  + [3.1 CSRs](Advanced_Interrupt_Architecture.md)
* [4 See Also](Advanced_Interrupt_Architecture.md)
  + [4.1 External Links](Advanced_Interrupt_Architecture.md)

### CSRs

AIA adds the following CSRs:

#### Machine-Level Window to Indirectly Accessed Registers

| Number | Read/Write | Width (bits) | Name | Description |
| --- | --- | --- | --- | --- |
| 0x350 | MRW | XLEN | `miselect` |  |
| 0x351 | MRW | XLEN | `mireg` |  |

#### Supervisor-Level Window to Indirectly Accessed Registers

| Number | Read/Write | Width (bits) | Name | Description |
| --- | --- | --- | --- | --- |
| 0x150 | SRW | XLEN | `siselect` | Supervisor indirect register select |
| 0x151 | SRW | XLEN | `sireg` | Supervisor indirect register alias |

#### Supervisor-Level Interrupts

| Number | Read/Write | Width (bits) | Name | Description |
| --- | --- | --- | --- | --- |
| 0x104 | SRW | 64 | `sie` | Supervisor interrupt-enable bits |
| 0x144 | SRW | 64 | `sip` | Supervisor interrupt-pending bits |
| 0x15C | SRW | SXLEN | `stopei` | Supervisor top external interrupt (only with an IMSIC) |
| 0xDB0 | SRO | SXLEN | `stopi` | Supervisor top interrupt |
| 0x114 | SRW | 32 | `sieh` | Upper 32 bits of `sie` (RV32 only) |
| 0x154 | SRW | 32 | `siph` | Upper 32 bits of `sip` (RV32 only) |

## APLIC (Advanced Platform-Level Interrupt Controller)

## IMSIC (Incoming Message-Signaled Interrupt Controller)

As the name implies, the IMSIC is designed to convert MSI notifications into interrupts.

Each IMSIC is associated with a single hart. An IMSIC consists of one or more *interrupt files*, at least one for each privilege level (except U-mode(?)). Each interrupt file corresponds to a single interrupt vector, but MSIs from multiple sources can be distinguished by *identity numbers*.

An interrupt file is always aligned on a 4-KiB (page) boundary. Only two 32-bit registers are specified:

| Offset | Name | Description |
| --- | --- | --- |
| `0x000` | `seteipnum_le` | For little-endian systems |
| `0x004` | `seteipnum_be` | For big-endian systems |

Writing a value `i` will set the pending bit of identity number `i`.

The MSI source can be determined by inspecting the `*topei` CSR. If it is non-zero, an interrupt has been signaled and the following bits are set:

| Bits | Description |
| --- | --- |
| 26:16 | Interrupt identity |
| 10:0 | Interrupt priority (same as identity) |

### CSRs

These CSRs are *indirectly* accessed by first writing `*iselect` and then reading or writing `*ireg`.

| ID | Name |
| --- | --- |
| `0x70` | `eidelivery` |
| `0x72` | `eithreshold` |
| `0x80` | `eip0` |
| `0x81` | `eip1` |
| … | … |
| `0xBF` | `eip63` |
| `0xC0` | `eie0` |
| `0xC1` | `eie1` |
| … | … |
| `0xFF` | `eie63` |

## See Also

### External Links

* [RISC-V Advanced Interrupt Architecture (AIA)](https://github.com/riscv/riscv-aia)

Retrieved from "<https://wiki.osdev.org/index.php?title=Advanced_Interrupt_Architecture&oldid=29741>"
