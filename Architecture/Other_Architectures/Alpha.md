---
title: "Alpha"
date: "22 January 2026, at 21:40."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Alpha&action=edit) to it. |  |

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

Alpha is a 64-bit RISC CPU architecture created by Digital Equipment Corporation (DEC).

## Contents

* [1 Features](#features)
* [2 Compiler support](#compiler-support)
* [3 Emulator support](#emulator-support)
* [4 External links](#external-links)

## Features

* Thirty-two 64-bit general purpose registers, `R0` to `R31`
  + `R31` always yields zero when read, writes are discarded
* Thirty-two double-precision (quadword, 64-bit) floating point registers, `F0` to `F31`
  + `F31` same as with its integer counterpart, this is always zero
* [Bi-endian](../../Uncategorized/Endianness.md "Endianness")
* SIMD instruction set extension, the Motion Video Instructions (MVI)

## Compiler support

* [GCC](../../Development_Tools_&_Languages/Toolchain/GCC.md "GCC")
* Compaq Compiler Kit

## Emulator support

* [QEMU](../../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU") (`qemu-system-alpha`)
* [AXPbox](https://github.com/lenticularis39/axpbox)
* [Open SIMH](https://opensimh.org/)

## External links

* [AlphaLinux wiki](http://www.alphalinux.org/wiki/index.php/Main_Page)
* [The Alpha AXP](https://devblogs.microsoft.com/oldnewthing/20170807-00/?p=96766) Review of the Alpha architecture by Raymond Chen

Retrieved from "<https://wiki.osdev.org/index.php?title=Alpha&oldid=29929>"
