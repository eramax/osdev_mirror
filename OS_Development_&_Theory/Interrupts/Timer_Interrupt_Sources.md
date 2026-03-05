---
title: "Timer Interrupt Sources"
date: "25 May 2025, at 22:48."
---

This page gives an overview of various [timers](../../Hardware_&_Drivers/Timers/Timers.md "Category:Timers") and their capabilities, advantages and disadvantages.

## Contents

* [1 Overview](Timer_Interrupt_Sources.md)
* [2 Timers (x86)](Timer_Interrupt_Sources.md)
  + [2.1 RTC](Timer_Interrupt_Sources.md)
  + [2.2 PIT](Timer_Interrupt_Sources.md)
  + [2.3 ACPI Power Management Timer](Timer_Interrupt_Sources.md)
  + [2.4 HPET](Timer_Interrupt_Sources.md)
  + [2.5 TSC](Timer_Interrupt_Sources.md)
  + [2.6 Local APIC timer (older)](Timer_Interrupt_Sources.md)
  + [2.7 Local APIC timer (newer, with TSC deadline mode)](Timer_Interrupt_Sources.md)
* [3 Timers (ARM)](Timer_Interrupt_Sources.md)
  + [3.1 Generic Timer](Timer_Interrupt_Sources.md)
  + [3.2 Local Timer](Timer_Interrupt_Sources.md)
  + [3.3 System Timer](Timer_Interrupt_Sources.md)
* [4 Precision](Timer_Interrupt_Sources.md)
* [5 Emulation](Timer_Interrupt_Sources.md)
* [6 Notes](Timer_Interrupt_Sources.md)
* [7 See also](Timer_Interrupt_Sources.md)
  + [7.1 Threads](Timer_Interrupt_Sources.md)

## Overview

|  | Architecture | Per CPU Core | Counter | Calibration Not Required | Fixed Frequency IRQ | IRQ on terminal count |
| --- | --- | --- | --- | --- | --- | --- |
| [RTC](../../Hardware_&_Drivers/Timers/RTC.md "RTC") | x86 PC | No | No | Yes | Yes | No |
| [PIT](../../Hardware_&_Drivers/Timers/PIT.md "PIT") | x86 PC | No | No | Yes | Yes | Yes |
| [ACPI Power Management Timer](../../Hardware_&_Drivers/Timers/ACPI_Timer.md "ACPI Timer") | x86 PC | No | Yes | Yes | No | No |
| [HPET](../../Hardware_&_Drivers/Timers/HPET.md "HPET") | x86 PC | No | Yes | Yes | Yes | Yes |
| [TSC](../../Uncategorized/TSC.md "TSC") | x86 PC | Yes | Yes | No | No | No |
| [Local APIC timer (older)](../../Hardware_&_Drivers/Timers/APIC_timer.md "APIC timer") | x86 PC | Yes | No | No | Yes | Yes |
| [Local APIC timer (newer)](../../Hardware_&_Drivers/Timers/APIC_timer.md "APIC timer") | x86 PC | Yes | Yes | No | No | Yes |
| [Generic Timer](../../Hardware_&_Drivers/Timers/ARM_Generic_Timer.md "ARM Generic Timer") | ARM | Yes | Yes | Yes | Configurable | Yes |
| [Local Timer](../../Hardware_&_Drivers/Timers/ARM_Local_Timer.md "ARM Local Timer") | ARM | No | No | Yes | Yes | Yes |
| [BCM System Timer](../../Hardware_&_Drivers/Timers/BCM_System_Timer.md "BCM System Timer") | ARM/BCM | No | Yes | Yes | Yes | Yes |

## Timers (x86)

### RTC

Discovery: Standard (assumed to exist)

Calibration: Not necessary

Access speed: Slow ISA IO ports

Counter: Not really (1 Hz if you use RTC's date/time)

Fixed frequency IRQ: Yes, up to 8 KHz (125 us) becoming unreliable at faster frequencies

IRQ on terminal count: No

### PIT

Discovery: Standard (assumed to exist, but may be emulated by HPET)

Calibration: Not necessary

Access speed: Slow ISA IO ports (or slow SMM emulation of ISA ports)

Counter: No

Fixed frequency IRQ: Yes, up to 596.591 KHz (1.676 us)

IRQ on terminal count: Yes, 828 ns precision

### ACPI Power Management Timer

Discovery: ACPI tables (FADT)

Calibration: Not necessary

Access speed: IO ports (may or may not be "faster, non-ISA IO ports")

Counter: Yes, 24-bit or 32-bit, monotonically increasing at 3.579545 MHz

Fixed frequency IRQ: No

IRQ on terminal count: No

### HPET

Discovery: ACPI tables (HPET)

Calibration: Not necessary

Access speed: Fast (typically memory mapped device)

Counter: Yes, 64-bit monotonically increasing at 10 MHz or better

Fixed frequency IRQ: Yes, up to 10 Mhz or better (100 ns or better)

IRQ on terminal count: Yes, 100 ns or better precision

### TSC

Discovery: CPUID

Calibration: Yes

Access speed: Very fast (built into CPU)

Counter: Yes, 64-bit monotonically increasing at CPU's clock speed (which can vary on old CPUs)

Fixed frequency IRQ: No

IRQ on terminal count: No

### Local APIC timer (older)

Discovery: MP specification table, ACPI tables (APIC/MADT)

Calibration: Yes

Access speed: Very fast (built into CPU)

Counter: No

Fixed frequency IRQ: Yes, depends on CPU's bus/link speed, typically 100 Mhz or better (10 ns or better)

IRQ on terminal count: Yes, depends on CPU's bus/link speed, typically 10 ns or better

### Local APIC timer (newer, with TSC deadline mode)

Discovery: MP specification table, ACPI tables (APIC/MADT)

Calibration: Yes

Access speed: Very fast (built into CPU)

Counter: Yes, 64-bit monotonically increasing at CPU's clock speed (which can vary on old CPUs)

Fixed frequency IRQ: No

IRQ on terminal count: Yes, depends on CPU's clock speed, typically 1 ns or better precision

## Timers (ARM)

### Generic Timer

Discovery: always present

Calibration: read CNTP\_FREQ system register

Access speed: Very fast (built into CPU)

Counter: Yes, CNTP\_CVAL and CNTV\_CVAL system registers

Fixed frequancy IRQ: Configurable (either CPU clock or fixed crystal clock)

IRQ on terminal count: Yes

### Local Timer

Discovery: always present

Calibration: No

Access speed: Moderate (using MMIO)

Counter: No

Fixed frequancy IRQ: Yes, 38.4 MHz

IRQ on terminal count: Yes

### System Timer

Discovery: on BCM2835-2837 SoC (Raspberry Pi)

Calibration: No

Access speed: Moderate (using MMIO)

Counter: Yes

Fixed frequancy IRQ: Yes

IRQ on terminal count: Yes

## Precision

For counters; ignoring "emulated with something else", the options in order of best precision are: TSC, HPET, ACPI power management timer

For fixed frequency IRQ; ignoring "emulated with something else", the options in order of best precision are: local APIC timer, HPET, PIT, RTC

For IRQ on terminal count (e.g. needed for "tickless"); ignoring "emulated with something else", in order of best precision are: local APIC timer in TSC deadline mode, local APIC timer without TSC deadline mode, HPET, PIT

## Emulation

Counters can be emulated in software using a fixed frequency IRQ (e.g. doing "tick++;" in the IRQ handler).

Fixed frequency IRQ can be emulated in software using IRQ on terminal count (e.g. just set the new count to the same value each time).

IRQ on terminal count can be emulated in software using a fixed frequency IRQ (e.g. doing "count--; if(count == 0)" in the IRQ handler).

## Notes

A "counter" is something you poll when you need to know how much time has passed (e.g. for file system timestamps, measuring how much CPU time each thread consumed, etc).

For local APIC timer, there's one per CPU. This is important for scalability (rather than many CPUs fighting to access the same single timer).

A good OS would detect which timers exist and determine their capabilities; then use this information to select the best timers to use for each different purposes.

## See also

### Threads

* <https://forum.osdev.org/viewtopic.php?p=277285#p277285>: Original Post by Brendan

Retrieved from "<https://wiki.osdev.org/index.php?title=Timer_Interrupt_Sources&oldid=29528>"
