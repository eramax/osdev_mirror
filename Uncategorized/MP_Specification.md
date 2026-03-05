---
title: "MP Specification"
date: "7 June 2024, at 13:37."
---

|  |  |
| --- | --- |
| [This page is under construction!](Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

## Contents

* [1 Introduction](#introduction)
* [2 Parts](#parts)
  + [2.1 MP Hardware](#mp-hardware)
  + [2.2 MP BIOS](#mp-bios)
  + [2.3 MP Tables](#mp-tables)
    - [2.3.1 MP Floating Pointer](#mp-floating-pointer)
    - [2.3.2 MP Configuration Table](#mp-configuration-table)
* [3 See Also](#see-also)
  + [3.1 On the Wiki](#on-the-wiki)
  + [3.2 External Links](#external-links)

## Introduction

The MP specification is designed to make multiprocessing OEM independent. This allows OS support without an OEM driver. Therefore, it makes multiprocessing and all it's problems open to the hobbyist. it is aimed at X86. Please note that X86 multiprocessing is strictly SMP.

## Parts

### MP Hardware

MP is implemented as PC-AT compatible. One processor runs at boot time, the BSP (Boot System Processor). All other CPUs, APs (Application Processors), are disabled either by hardware or the BIOS (or both). The APs have to be enabled by the OS (hence AT compatibility), via APIC IPIs (INIT & STARTUP). Before enabling, they are in a halt state with interrupts disabled (however INIT & STARTUP IPIs are not masked).

### MP BIOS

The BIOS has to construct MP tables based on the detected/known configuration. These are then used by a MP-capable OS.

### MP Tables

#### MP Floating Pointer

#### MP Configuration Table

## See Also

### On the Wiki

* [SMP](SMP.md "SMP")
* [Multiprocessing](../OS_Development_&_Theory/Processes_&_Threads/Multiprocessing.md "Multiprocessing")

### External Links

* [MP Specification](http://www.intel.com/design/pentium/datashts/24201606.pdf)

Retrieved from "<https://wiki.osdev.org/index.php?title=MP_Specification&oldid=29078>"
