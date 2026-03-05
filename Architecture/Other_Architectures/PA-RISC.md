---
title: "PA-RISC"
date: "22 January 2026, at 17:08."
---

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

**PA-RISC** (Precision Architecture RISC) also known as **HPPA** (Hewlett Packard Precision Architecture) is a RISC CPU architecture created by Hewlett Packard in 1985. Its most common use was on the HP 9000 line of servers and workstations. Officially it was succeeded by PA-WideWord, a VLIW-based architecture, later renamed to [Itanium](IA-64.md "IA-64"). The last CPU was the PA-8900 "Shortfin" released in 2005 and the last HP workstation using a PA-RISC CPU (PA-8800 or PA-8900) was the HP 9000 c8000, introduced in 2004.

## Contents

* [1 Features](#features)
* [2 Compiler support](#compiler-support)
* [3 OS support](#os-support)
* [4 Emulator support](#emulator-support)
* [5 References](#references)
* [6 External links](#external-links)

## Features

* Originally 32-bit for PA1.0, extended to 64-bit in PA2.0
* Thirty-two general purpose integer registers (`GR0` to `GR31`):
  + `GR0` to `GR2` and `GR31` are special:
    - `GR0` always yields zero when read, any value that is written to it is discarded
    - `GR1` holds the result of the `addil` instruction
    - `GR2` return address for the branch and link instructions, also called "return pointer". [GAS](../../Uncategorized/GAS.md "GAS") also names it `rp`.
    - `GR31` return address for the "branch external" instructions
    - Additionally, `GR30` is commonly used as the stack pointer register, with the `sp` name aliased to it
  + [GAS](../../Uncategorized/GAS.md "GAS") uses the `r` prefix instead of `GR`
* Floating point registers, thirty-two in PA2.0 and sixteen in PA1.0 (`fr0` to `fr31` in [GAS](../../Uncategorized/GAS.md "GAS") for the double-word format):
  + For PA2.0, these registers can be accessed either as 32 bit registers or 64 bit ones
* [Big-endian](../../Uncategorized/Endianness.md "Endianness") only in PA1.0, optionally bi-endian for versions ≥1.1
* SIMD extensions (Multimedia Acceleration eXtensions—MAX), added in PA2.0
* Branch delay slot, which can be skipped (nullified) by setting the `n` bit present on the branch instructions; in assembly this is done using the `,n` completer (e.g. `bv,n r0(rp)`)

## Compiler support

* [GCC](../../Development_Tools_&_Languages/Toolchain/GCC.md "GCC"), running on Linux and HP-UX, along with glibc (GNU C Standard Library) support[[1]](PA-RISC.md)
* HP C/aC++ compiler, included with HP-UX

## OS support

* HP-UX, HP's commercial proprietary UNIX variant that supported PA-RISC until version 11.31
* NetBSD has a Tier 2 port available
* Linux, from the PA-RISC/Linux project, mainline support merged in version 2.6

## Emulator support

* [QEMU](../../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU"), can emulate the HP B160L (PA-7100LC, 32-bit, PA1.1) and the HP C3700 workstations (PA-8700, 64-bit, PA2.0) [[2]](PA-RISC.md)

## References

1. [↑](PA-RISC.md) [GCC - GNU Compiler Collection - Linux on PA-RISC](https://parisc.docs.kernel.org/en/latest/gcc.html)
2. [↑](PA-RISC.md) [QEMU for PA-RISC overview](https://parisc.docs.kernel.org/en/latest/qemu.html)

## External links

* [PA-RISC 2.0 Architecture](http://ftp.parisc-linux.org/docs/arch/parisc2.0.pdf) In-depth full description of the architecture
* [PA-RISC 1.1 Architecture and Instruction Set Reference Manual](https://parisc.docs.kernel.org/en/latest/_downloads/f15883d2c095ac4e7606ac263ab8d883/Pa11_acd.pdf)
* [HP References & Manuals](https://web.archive.org/web/20150421181801/http://h21007.www2.hp.com/portal/site/dspp/menuitem.1b39e60a9475acc915b49c108973a801?chid=6dc55e210a66a010VgnVCM100000275d6e10RCRD) Archive of HP documentation, including PA-RISC
* [OpenPA](https://www.openpa.net/) PA-RISC information archive
* [PA-RISC Processors](https://www.openpa.net/pa-risc_processors.html)
* <http://ftp.parisc-linux.org/docs/arch/> More documentation on the ABI, the firmware enviroment and the ISA itself
* [PA-RISC 2.0 Firmware Architecture Reference Specification Version 0.36](http://ftp.parisc-linux.org/docs/arch/pdc.pdf)
* [64-Bit Runtime Architecture for PA-RISC 2.0](http://ftp.parisc-linux.org/docs/arch/pa64rt.pdf) PA-RISC 2.0 [ABI](https://wiki.osdev.org/index.php?title=ABI&action=edit&redlink=1 "ABI (page does not exist)")
* [NetBSD/hppa](https://wiki.netbsd.org/ports/hppa/)
* [Linux on PA-RISC](https://parisc.docs.kernel.org/en/latest/)
* [Technical Documentation - Linux on PA-RISC](https://parisc.docs.kernel.org/en/latest/technical_documentation.html) Assortment of technical documentation related to PA-RISC, also includes documentation on HP workstation chipsets, user and service manuals
* [QEMU for PA-RISC overview](https://parisc.docs.kernel.org/en/latest/qemu.html) General instructions on how to use QEMU's PA-RISC emulation, not restricted to just running Linux
* [QEMU PA-RISC Emulation](https://www.openpa.net/qemu_pa-risc_emulation.html) More on QEMU for this architecture
* [Hewlett Packard PA-8800 RISC](https://web.archive.org/web/20150518101220/http://www.lostcircuits.com/mambo//index.php?option=com_content&task=view&id=42&Itemid=42) Overview of the PA-8800 processor
* [HP PA-RISC Assembly Crash Course](https://kaashif.co.uk/2019/04/18/hp-pa-risc-assembly-crash-course/)

Retrieved from "<https://wiki.osdev.org/index.php?title=PA-RISC&oldid=29921>"
