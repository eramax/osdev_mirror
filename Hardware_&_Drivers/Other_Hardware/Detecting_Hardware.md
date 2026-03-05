---
title: "Detecting Hardware"
date: "10 July 2023, at 17:33."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Detecting_Hardware&action=edit) to it. |  |

One of the main roles of an operating system is to detect hardware that can be used.

## x86

Typically, on newer [x86](../../Architecture/x86/X86.md "X86") hardware there is [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI"), which lets the operating system to detect hardware. If there is no ACPI, then you can't do more than assume that standard buses like [PCI](../Bus/PCI.md "PCI") exist.

After parsing the [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI") structures, you should enumerate whatever is connected to the buses and controllers found in ACPI. Then you should enumerate whatever is connected to whatever found in the first enumeration. This can include [PCI](../Bus/PCI.md "PCI"), [PS/2 controllers](../../Uncategorized/2_Controller_3.md "\"8042\" PS/2 Controller"), or whatever.

For example, after scanning the [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI") structures, you will typically find some form of [PCI](../Bus/PCI.md "PCI"). Then you find [USB](../Bus/USB.md "USB") host controllers connected to PCI. Then you might find external [ATA](https://wiki.osdev.org/ATA "ATA") hard disks, [SCSI](../Storage/SCSI.md "SCSI") flash drives, or printers, or mice, or whatever, which are connected to USB host controllers.

A rule of thumb when initialising devices is to start from those that are less likely to be emulated, for example you need to initialise [USB](../Bus/USB.md "USB") host controllers before initialising the [PS/2 controller](../../Uncategorized/2_Controller_3.md "\"8042\" PS/2 Controller"), as the latter is more likely to be emulated through USB Legacy Support.

Retrieved from "<https://wiki.osdev.org/index.php?title=Detecting_Hardware&oldid=28187>"
