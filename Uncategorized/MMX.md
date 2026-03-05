---
title: "MMX"
date: "12 January 2026, at 03:39."
---

| Real numbers, coprocessors and vector units |
| --- |
| Technical |
| [Floating Point Number](Floating_Point_Number.md "Floating Point Number") |
| X86 implementations |
| [X87 FPU](FPU.md "FPU")  MMX  [SSE](SSE.md "SSE")  [AVX](AVX.md "AVX") |

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=MMX&action=edit) to it. |  |

## Contents

* [1 Overview](#overview)
  + [1.1 Technical Details](#technical-details)
  + [1.2 Detection](#detection)
* [2 Current status](#current-status)

# Overview

MMX is a SIMD technology (single instruction, multiple data) introduced by Intel on January 8, 1997 with their P5 "Pentium" processor line named "Pentium with MMX Technology". It has been superseded by [SSE](SSE.md "SSE") and now [AVX](AVX.md "AVX").

## Technical Details

MMX is accessed using 8 CPU registers (MM0 to MM7). Each register is 64 bits wide and can be used to hold 64-bit integers or multiple smaller integers packed. One instruction can be applied to two 32-bit integers, four 16-bit integers, or 8 8-bit integers at once.

## Detection

The bit for MMX can be found on CPUID page 1, in EDX bit 23.

# Current status

MMX has been long made obsolete by the [SSE](SSE.md "SSE") and [AVX](AVX.md "AVX") SIMD extensions, however for compatibility modern x86 CPUs still support this instruction set.

Retrieved from "<https://wiki.osdev.org/index.php?title=MMX&oldid=29873>"
