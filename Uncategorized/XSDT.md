---
title: "XSDT"
date: "1 January 2025, at 17:12."
---

| [ACPI](../Booting_&_Firmware/ACPI/ACPI.md "ACPI") |
| --- |
|  |
| [RSDP](../Booting_&_Firmware/ACPI/RSDP.md "RSDP") |
| Fixed Tables |
| [BGRT](BGRT.md "BGRT")  [FADT](../Booting_&_Firmware/ACPI/FADT.md "FADT")  [MADT](../Booting_&_Firmware/ACPI/MADT.md "MADT")  [RSDT](../Booting_&_Firmware/ACPI/RSDT.md "RSDT")/XSDT  [SRAT](SRAT.md "SRAT")  [WAET](WAET.md "WAET") |
| Differentiated Tables |
| [DSDT](../Booting_&_Firmware/ACPI/DSDT.md "DSDT")  [SSDT](../Booting_&_Firmware/ACPI/SSDT.md "SSDT")  [AML](../Booting_&_Firmware/ACPI/AML.md "AML") |
| Tools/Libs |
| [ACPICA](../Booting_&_Firmware/ACPI/ACPICA.md "ACPICA")  [uACPI](../Booting_&_Firmware/ACPI/UACPI.md "UACPI")  [LAI](LAI.md "LAI") |

**eXtended System Descriptor Table (XSDT)** - the 64-bit version of the ACPI [RSDT](../Booting_&_Firmware/ACPI/RSDT.md "RSDT")

## Contents

* [1 Introduction](#introduction)
* [2 Detecting the XSDT](#detecting-the-xsdt)
* [3 Validating the XSDT](#validating-the-xsdt)
* [4 Structure](#structure)
  + [4.1 Header fields](#header-fields)
    - [4.1.1 Signature](#signature)
    - [4.1.2 Length](#length)
    - [4.1.3 Checksum](#checksum)
  + [4.2 Other fields](#other-fields)
* [5 How to use](#how-to-use)
* [6 What can you find?](#what-can-you-find)
  + [6.1 Defined by ACPI](#defined-by-acpi)
  + [6.2 Reserved by ACPI](#reserved-by-acpi)
* [7 What's next?](#whats-next)

## Introduction

*"the XSDT provides identical functionality to the RSDT but accommodates physical addresses of DESCRIPTION HEADERs that are larger than 32-bits."* - ACPI Specification v5.0. This means all addresses are now 64 bits. If the pointer to the XSDT is valid, the OS ***MUST*** use the XSDT. All of the addresses will probably be 32 bits, and if you are not using PAE, you couldn't use higher than 32 bits, but the spec says you should use this anyway.

## Detecting the XSDT

To find the XSDT you need first to locate and check the [RSDP](../Booting_&_Firmware/ACPI/RSDP.md "RSDP"), then use the XsdtPointer (if it exists).

## Validating the XSDT

You only need to sum all the bytes in the table and compare the result to 0.

## Structure

The XSDT is the main System Description Table. However there are many kinds of SDT. All the SDT may be split into two parts. One (the header) which is common to all the SDT and another (data) which is different for each table.
The structure of the header is:

```cpp
struct ACPISDTHeader {
  char Signature[4];
  uint32_t Length;
  uint8_t Revision;
  uint8_t Checksum;
  char OEMID[6];
  char OEMTableID[8];
  uint32_t OEMRevision;
  uint32_t CreatorID;
  uint32_t CreatorRevision;
};
```markdown
### Header fields

#### Signature

All the ACPI tables have a 4 byte Signature field (except the RSDP which has an 8 byte one). Using the signature, you can determine what table are you working with.

#### Length

Total size of the table, inclusive of the header.

#### Checksum

A 8 bit checksum field of the whole table, inclusive of the header. All bytes of the table summed must be equal to 0 (mod 0x100). You should always do a checksum of the table before using it, even if you found the table linked by other tables.

```cpp
bool doChecksum(ACPISDTHeader *tableHeader)
{
    unsigned char sum = 0;

    for (int i = 0; i < tableHeader->Length; i++)
    {
        sum += ((char *) tableHeader)[i];
    }

    return sum == 0;
}
```markdown
### Other fields

The XSDT contains pointers to other tables:

```asm
struct XSDT {
  struct ACPISDTHeader h;
  uint64_t PointerToOtherSDT[(h.Length - sizeof(h)) / 8];
};
```markdown
**Important**: Note that the 'PointerToOtherSDT' field as defined above should be aligned to a 4-byte boundary and not the default 8-byte alignment for a uint64\_t.
The offset to the first pointer from the beginning of the XSDT table is 36 bytes.

## How to use

Well, suppose you want to find the [FADT](../Booting_&_Firmware/ACPI/FADT.md "FADT"). The FADT, being a SDT has a ACPISDTHeader. It's signature is "FACP".
You may use this code:

```rust
void *findFACP(void *RootSDT)
{
    XSDT *xsdt = (XSDT *) RootSDT;
    int entries = (xsdt->h.Length - sizeof(xsdt->h)) / 8;

    for (int i = 0; i < entries; i++)
    {
        ACPISDTHeader *h = (ACPISDTHeader *) xsdt->PointerToOtherSDT[i];
        if (!strncmp(h->Signature, "FACP", 4))
            return (void *) h;
    }

    // No FACP found
    return NULL;
}
```

## What can you find?

### Defined by ACPI

The ACPI Specification 5.0 has direct definitions for the following System Descriptor tables, identified by their signatures:

* "APIC": Multiple APIC Description Table ([MADT](../Booting_&_Firmware/ACPI/MADT.md "MADT"))
* "BGRT": Boot Graphics Resource Table ([BGRT](BGRT.md "BGRT"); only supported on UEFI systems)
* "BERT": Boot Error Record Table ([BERT](https://wiki.osdev.org/index.php?title=BERT&action=edit&redlink=1 "BERT (page does not exist)"))
* "CPEP": Corrected Platform Error Polling Table ([CPEP](https://wiki.osdev.org/index.php?title=CPEP&action=edit&redlink=1 "CPEP (page does not exist)"))
* "DSDT": Differentiated System Description Table ([DSDT](../Booting_&_Firmware/ACPI/DSDT.md "DSDT"))
* "ECDT": Embedded Controller Boot Resources Table ([ECDT](https://wiki.osdev.org/index.php?title=ECDT&action=edit&redlink=1 "ECDT (page does not exist)"))
* "EINJ": Error Injection Table ([EINJ](https://wiki.osdev.org/index.php?title=EINJ&action=edit&redlink=1 "EINJ (page does not exist)"))
* "ERST": Error Record Serialization Table ([ERST](https://wiki.osdev.org/index.php?title=ERST&action=edit&redlink=1 "ERST (page does not exist)"))
* "FACP": Fixed ACPI Description Table ([FADT](../Booting_&_Firmware/ACPI/FADT.md "FADT"))
* "FACS": Firmware ACPPI Control Structure ([FACS](https://wiki.osdev.org/index.php?title=FACS&action=edit&redlink=1 "FACS (page does not exist)"))
* "HEST": Hardware Error Source Table ([HEST](https://wiki.osdev.org/index.php?title=HEST&action=edit&redlink=1 "HEST (page does not exist)"))
* "MSCT": Maximum System Characteristics Table ([MSCT](https://wiki.osdev.org/index.php?title=MSCT&action=edit&redlink=1 "MSCT (page does not exist)"))
* "MPST": Memory Power State Table ([MPST](https://wiki.osdev.org/index.php?title=MPST&action=edit&redlink=1 "MPST (page does not exist)"))
* "OEMx": OEM Specific Information Tables (Any table with a signature beginning with "OEM" falls into this definition)
* "PMTT" Platform Memory Topology Table ([PMTT](https://wiki.osdev.org/index.php?title=PMTT&action=edit&redlink=1 "PMTT (page does not exist)"))
* "PSDT": Persistent System Description Table ([PSDT](https://wiki.osdev.org/index.php?title=PSDT&action=edit&redlink=1 "PSDT (page does not exist)"))
* "RASF": ACPI RAS FeatureTable ([RASF](https://wiki.osdev.org/index.php?title=RASF&action=edit&redlink=1 "RASF (page does not exist)"))
* "RSDT": Root System Description Table ([RSDT](../Booting_&_Firmware/ACPI/RSDT.md "RSDT"); 32-bit version of the XSDT)
* "SBST": Smart Battery Specification Table ([SBST](https://wiki.osdev.org/index.php?title=SBST&action=edit&redlink=1 "SBST (page does not exist)"))
* "SLIT": System Locality System Information Table ([SLIT](https://wiki.osdev.org/index.php?title=SLIT&action=edit&redlink=1 "SLIT (page does not exist)"))
* "SRAT": System Resource Affinity Table ([SRAT](SRAT.md "SRAT"))
* "SSDT": Secondary System Description Table ([SSDT](../Booting_&_Firmware/ACPI/SSDT.md "SSDT"))
* "XSDT": Extended System Description Table (This wiki page; included for completeness)

### Reserved by ACPI

The ACPI specification maintains reservations for additional third party defined description tables. Each third party submitting a request for a reservation also maintains a specification for these tables, located on individual sites. See the ACPI spec ([[1]](https://uefi.org/specifications)) for more information.

## What's next?

You should now parse each table pointed by the XSDT. (Probably you will need only the [FADT](../Booting_&_Firmware/ACPI/FADT.md "FADT"), the [SSDT](../Booting_&_Firmware/ACPI/SSDT.md "SSDT") and the [MADT](../Booting_&_Firmware/ACPI/MADT.md "MADT"))

Retrieved from "<https://wiki.osdev.org/index.php?title=XSDT&oldid=29335>"
