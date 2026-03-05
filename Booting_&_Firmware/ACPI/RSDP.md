---
title: "RSDP"
date: "16 August 2023, at 14:43."
---

| [ACPI](ACPI.md "ACPI") |
| --- |
|  |
| RSDP |
| Fixed Tables |
| [BGRT](../../Uncategorized/BGRT.md "BGRT")  [FADT](FADT.md "FADT")  [MADT](MADT.md "MADT")  [RSDT](RSDT.md "RSDT")/[XSDT](../../Uncategorized/XSDT.md "XSDT")  [SRAT](../../Uncategorized/SRAT.md "SRAT")  [WAET](../../Uncategorized/WAET.md "WAET") |
| Differentiated Tables |
| [DSDT](DSDT.md "DSDT")  [SSDT](SSDT.md "SSDT")  [AML](AML.md "AML") |
| Tools/Libs |
| [ACPICA](ACPICA.md "ACPICA")  [uACPI](UACPI.md "UACPI")  [LAI](../../Uncategorized/LAI.md "LAI") |

**RSDP** (Root System Description Pointer) is a data structure used in the [ACPI](ACPI.md "ACPI") programming interface.

In ACPI Version 1.0 it has this structure:

```cpp
struct RSDP_t {
 char Signature[8];
 uint8_t Checksum;
 char OEMID[6];
 uint8_t Revision;
 uint32_t RsdtAddress;
} __attribute__ ((packed));
```

since Version 2.0 it has been extended:

```cpp
struct XSDP_t {
 char Signature[8];
 uint8_t Checksum;
 char OEMID[6];
 uint8_t Revision;
 uint32_t RsdtAddress;      // deprecated since version 2.0

 uint32_t Length;
 uint64_t XsdtAddress;
 uint8_t ExtendedChecksum;
 uint8_t reserved[3];
} __attribute__ ((packed));
```

## Contents

* [1 Detecting the RSDP](#detecting-the-rsdp)
* [2 Validating the RSDP](#validating-the-rsdp)
  + [2.1 Detecting ACPI Version](#detecting-acpi-version)
  + [2.2 Checksum validation](#checksum-validation)
* [3 Explaining the fields](#explaining-the-fields)
  + [3.1 Always present](#always-present)
    - [3.1.1 Signature](#signature)
    - [3.1.2 Checksum](#checksum)
    - [3.1.3 OEMID](#oemid)
    - [3.1.4 Revision](#revision)
    - [3.1.5 Rsdt Address](#rsdt-address)
  + [3.2 Since Version 2.0](#since-version-20)
    - [3.2.1 Length](#length)
    - [3.2.2 Xsdt Address](#xsdt-address)
    - [3.2.3 Extended Checksum](#extended-checksum)
    - [3.2.4 Reserved](#reserved)
* [4 What's next?](#whats-next)

## Detecting the RSDP

The RSDP is either located within the first 1 KB of the [EBDA](../../Uncategorized/EBDA.md "EBDA") (Extended BIOS Data Area) (a 2 byte real mode segment pointer to it is located at 0x40E), or in the memory region from 0x000E0000 to 0x000FFFFF (the main [BIOS](../Firmware/BIOS.md "BIOS") area below 1 MB). To find the table, the Operating System has to find the "RSD PTR " string (notice the last space character) in one of the two areas. This signature is always on a 16 byte boundary.

If you're using UEFI, you can find it somewhere in EFI\_SYSTEM\_TABLE. Thus, there's no need for searching the RAM.

**Note**: The standard methods to find the RSDP may not work on UEFI systems. Because of that, finding it inside EFI\_SYSTEM\_TABLE is the correct and reliable method (see ACPI 6.2 section 5.2.5.2 'Finding the RSDP on UEFI Enabled Systems').

When booting with a multiboot2 compliant loader, a copy of the RSDP is contained in the ACPI new RSDP or ACPI old RSDP tag respectively.

## Validating the RSDP

Once you have found the RSDP Table you have to see what version of ACPI the BIOS is using, then you must check that the checksum is valid.

### Detecting ACPI Version

The ACPI Version can be detected using the Revision field in the RSDP. If this field contains 0, then ACPI Version 1.0 is used. For subsequent versions (ACPI version 2.0 to 6.1), the value 2 is used [[1]](http://www.uefi.org/sites/default/files/resources/ACPI_6_1.pdf). The exact version of ACPI can be deduced via the [FADT](FADT.md "FADT") table.

### Checksum validation

Before the RSDP is relied upon you should check that the checksum is valid.
For ACPI 1.0 (the first structure) you add up every byte in the structure and make sure the lowest byte of the result is equal to zero. For ACPI 2.0 and later you'd do exactly the same thing for the original (ACPI 1.0) part of the second structure, and then do it again for the fields that are part of the ACPI 2.0 extension.

## Explaining the fields

### Always present

#### Signature

This 8-byte string (not null terminated!) must contain "RSD PTR ". It stands on a 16-byte boundary.

#### Checksum

The value to add to all the other bytes (of the Version 1.0 table) to calculate the Checksum of the table. If this value added to all the others and casted to byte isn't equal to 0, the table must be ignored.

#### OEMID

The specification says: "An OEM-supplied string that identifies the OEM".

#### Revision

The revision of the ACPI. Larger revision numbers are backward compatible to lower revision numbers. See [Detecting ACPI Version](#detecting-acpi-version) for further information.

#### Rsdt Address

32-bit physical (I repeat: physical) address of the [RSDT](RSDT.md "RSDT") table.

---

### Since Version 2.0

#### Length

The size of the entire table since offset 0 to the end.

#### Xsdt Address

64-bit physical address of the [XSDT](../../Uncategorized/XSDT.md "XSDT") table. If you detect ACPI Version 2.0 you should use this table instead of RSDT even on IA-32, casting the address to uint32\_t.

#### Extended Checksum

This field is used to calculate the checksum of the entire table, including both checksum fields.

#### Reserved

3 bytes to be ignored in reading and that must not be written.

## What's next?

Well, you should now parse the [RSDT](RSDT.md "RSDT") (or [XSDT](../../Uncategorized/XSDT.md "XSDT")).

Retrieved from "<https://wiki.osdev.org/index.php?title=RSDP&oldid=28277>"
