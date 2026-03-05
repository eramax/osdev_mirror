---
title: "ACPI Timer"
date: "25 May 2025, at 22:40."
---

The ACPI Power Management Timer is a very simple timer which runs at 3.579545 MHz and generates a SCI when the counter has overflown. It is extremely limited (you cannot set custom rates, for example). It is recommended to use other timers, like the [HPET](HPET.md "HPET") or the [APIC Timer](APIC_timer.md "APIC timer").

## Contents

* [1 Detecting the ACPI Power Management Timer](#detecting-the-acpi-power-management-timer)
* [2 24-bit and 32-bit mode](#24-bit-and-32-bit-mode)
* [3 Reading the counter value](#reading-the-counter-value)
* [4 Counter value](#counter-value)
* [5 IRQs](#irqs)
* [6 See Also](#see-also)
  + [6.1 External Links](#external-links)

## Detecting the ACPI Power Management Timer

The computer must obviously support [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI") first. Then, you need to look into the [RSDP](../../Booting_&_Firmware/ACPI/RSDP.md "RSDP") to get the [RSDT](../../Booting_&_Firmware/ACPI/RSDT.md "RSDT") or [XSDT](../../Uncategorized/XSDT.md "XSDT"), to find the [FADT](../../Booting_&_Firmware/ACPI/FADT.md "FADT") table. Once you got it, you need to check if the PMTimerLength is 4. If it isn't, then you must assume the timer is not available. Then, if the ACPI revision is 2 or greater, and the X\_PMTimerBlock Generic Address Structure is available (check if the address is not 0), use it. Otherwise, use PMTimerBlock as an IO port.

## 24-bit and 32-bit mode

The ACPI Power Management Timer supports 24 and 32 bit counters. To check if the counter is 32 bit, simply check if bit 8 of FADT Flags if set.

## Reading the counter value

If using X\_PMTimerBlock:

* Check in which address space the address is:
  + If it's MMIO: map the address into virtual memory and read the counter as an unsigned 32 bit integer from it
  + If it's IO: read the counter as unsigned 32 bit integer from IO

Else if using PMTimerBlock:

* Read the counter as an unsigned 32 bit integer from IO

## Counter value

| Bits | Description |
| --- | --- |
| 0:23 | The 24 bits of the counter. |
| 24:31 | The upper 8 bits of the counter, if it's a 32 bit one. If the counter is 24 bit, then they're 0. |

## IRQs

The ACPI Power Management Timer generates a SCI when the counter has overflown. To know more about SCIs, see [FADT#SCI\_Interrupt](../../Booting_&_Firmware/ACPI/FADT.md "FADT").

## See Also

### External Links

* <https://uefi.org/specs/ACPI/6.5_A/04_ACPI_Hardware_Specification.html#power-management-timer>

Retrieved from "<https://wiki.osdev.org/index.php?title=ACPI_Timer&oldid=29526>"
