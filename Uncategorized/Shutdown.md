---
title: "Shutdown"
date: "15 October 2025, at 16:48."
---

In order to shutdown the computer, you need to use some sort of power management. Either [APM](APM.md "APM") or [ACPI](../Booting_&_Firmware/ACPI/ACPI.md "ACPI").

## Contents

* [1 APM](#apm)
* [2 ACPI](#acpi)
* [3 Emulator-specific methods](#emulator-specific-methods)
  + [3.1 QEMU with custom BIOS (and Q35)](#qemu-with-custom-bios-and-q35)
* [4 See Also](#see-also)
  + [4.1 Articles](#articles)
  + [4.2 External Links](#external-links)

## APM

This is the basic sequence of APM commands that must be given in order to shut down a computer. For details on exactly how to implement these steps, see the [APM](APM.md "APM") article.

* Perform an installation check.
* Check if the APM version is **at least** 1.1
* Disconnect any existing APM interface.
* Connect the Real Mode interface.
* Tell the APM that your driver supports version 1.1
* Enable power management for all devices.
* Set the power state for all devices to "Off" (03h).

If the APM version is 1.0 (or the APM isn't told that your code supports version 1.1, so it will run as 1.0 for legacy purposes) it isn't possible to set the power state for all devices (maybe it's possible to shut each device down individually)

## ACPI

[ACPI Shutdown code with good explanation in C](http://forum.osdev.org/viewtopic.php?t=16990 "topic:16990")

A summary of ACPI shutdown from the above forum post:

> The ACPI shutdown is technically a really simple thing all that is needed is a `outw(PM1a_CNT, SLP_TYPa | SLP_EN );` and the computer is powered off. The problem lies in the gathering of these values especialy since the `SLP_TYPa` is in the `\_S5` object which is in the `DSDT` and therefore AML encoded.

**Warning:** the code above shouldn't be used in production. There are many things the author skips, like calling the \_PTS method. A real AML interpreter is required for that, like for example, ACPICA.

On many hardware calling \_PTS is required and failing to call it will cause shutdown to fail, or cause hw to freeze in some half-shutdown phase. This phenomenon mostly occurs on laptops, but also occurs on desktops.

## Emulator-specific methods

In some cases (such as testing), you may want a poweroff method, but not need it to work on real hardware.

In Bochs, and older versions of QEMU(than 2.0), you can do the following:

```erlang
outw(0xB004, 0x2000);
```

In newer versions of QEMU, you can do shutdown with:

```erlang
outw(0x604, 0x2000);
```

In Virtualbox, you can do shutdown with:

```erlang
outw(0x4004, 0x3400);
```

In Cloud Hypervisor, you can do shutdown with:

```erlang
outw(0x600, 0x34);
```

### QEMU with custom BIOS (and Q35)

If you use a custom BIOS with QEMU you'll notice that nothing is present on port `0x604`. This is because shutdown is managed by the ICH9 LPC, which needs to be initialized.

The general steps are:

1. Scan the PCI bus for the LPC. Note that MMIO won't be accessible either until it set up by the MCH, so you will have to either:
   * Set a base address for the PCIe configuration registers by writing `addr[63:32]` and `addr[31:0]` to `0x64` and `0x60` to the MCH configuration space (through I/O ports).
   * Only use I/O ports and ignore MMIO.
2. Enable port I/O access for the LPC.
3. Set `PMBASE` to `0x600`, located at `0x40` in the PCI configuration space.
4. Set `ACPI_EN` in `ACPI_CNTL`, located at bit 7 at `0x44` in the PCI configuration space.

Given that the location of the LPC is fixed, you can also hardcode the addresses, if you wish.

## See Also

### Articles

* [Reboot](../Booting_&_Firmware/Boot/Reboot.md "Reboot")

### External Links

* [ICH9 datasheet](https://www.intel.com/content/dam/doc/datasheet/io-controller-hub-9-datasheet.pdf)

Retrieved from "<https://wiki.osdev.org/index.php?title=Shutdown&oldid=29710>"
