---
title: "BGRT"
date: "7 June 2024, at 13:37."
---

| [ACPI](../Booting_&_Firmware/ACPI/ACPI.md "ACPI") |
| --- |
|  |
| [RSDP](../Booting_&_Firmware/ACPI/RSDP.md "RSDP") |
| Fixed Tables |
| BGRT  [FADT](../Booting_&_Firmware/ACPI/FADT.md "FADT")  [MADT](../Booting_&_Firmware/ACPI/MADT.md "MADT")  [RSDT](../Booting_&_Firmware/ACPI/RSDT.md "RSDT")/[XSDT](XSDT.md "XSDT")  [SRAT](SRAT.md "SRAT")  [WAET](WAET.md "WAET") |
| Differentiated Tables |
| [DSDT](../Booting_&_Firmware/ACPI/DSDT.md "DSDT")  [SSDT](../Booting_&_Firmware/ACPI/SSDT.md "SSDT")  [AML](../Booting_&_Firmware/ACPI/AML.md "AML") |
| Tools/Libs |
| [ACPICA](../Booting_&_Firmware/ACPI/ACPICA.md "ACPICA")  [uACPI](../Booting_&_Firmware/ACPI/UACPI.md "UACPI")  [LAI](LAI.md "LAI") |

The Boot Graphics Record Table (BGRT) is an optional [ACPI](../Booting_&_Firmware/ACPI/ACPI.md "ACPI") table which contains a pointer to the image that has been drawn during boot.

## Contents

* [1 Table structure](#table-structure)
* [2 Fields](#fields)
  + [2.1 Status](#status)
  + [2.2 Image type](#image-type)
  + [2.3 Image address](#image-address)
  + [2.4 Image offsets](#image-offsets)

## Table structure

| Offset (hex) | Length | Description |
| --- | --- | --- |
| 00 | 4 | Signature 'BGRT' |
| 04 | 4 | Length of the table (in bytes, including header) |
| 08 | 1 | Revision |
| 09 | 1 | Checksum |
| 0a | 6 | OEM ID |
| 10 | 8 | OEM Table ID |
| 18 | 4 | OEM Revision |
| 1c | 4 | Creator ID |
| 20 | 4 | Creator revision |
| 24 | 2 | Version ID (must be 1) |
| 26 | 1 | Status |
| 27 | 1 | Image type |
| 28 | 8 | Image address |
| 30 | 4 | Image X offset |
| 34 | 4 | Image Y offset |

## Fields

### Status

Indicates the image's status.

| Bits | Description |
| --- | --- |
| 0 | Displayed |
| 1:2 | Orientation offset |
| 3:7 | Reserved (must be 0) |

Orientation offset:

* 0b00: no offset
* 0b01: 90º
* 0b10: 180º
* 0b11: 270º

### Image type

0: Image is a bitmap

1-255: Reserved

### Image address

64-bit physical address to an in-memory copy of the displayed image. It can be a 24 bit bitmap (0xRRGGBB) or a 32 bit bitmap (0xrrRRGGBB), where lowercase R means reserved.

### Image offsets

Describes the offsets to the (X, Y) of the screen for the top left image corner.

Retrieved from "<https://wiki.osdev.org/index.php?title=BGRT&oldid=29081>"
