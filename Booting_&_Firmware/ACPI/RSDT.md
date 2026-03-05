---
title: "RSDT"
date: "10 July 2023, at 17:51."
---

| [ACPI](ACPI.md "ACPI") |
| --- |
|  |
| [RSDP](RSDP.md "RSDP") |
| Fixed Tables |
| [BGRT](../../Uncategorized/BGRT.md "BGRT")  [FADT](FADT.md "FADT")  [MADT](MADT.md "MADT")  RSDT/[XSDT](../../Uncategorized/XSDT.md "XSDT")  [SRAT](../../Uncategorized/SRAT.md "SRAT")  [WAET](../../Uncategorized/WAET.md "WAET") |
| Differentiated Tables |
| [DSDT](DSDT.md "DSDT")  [SSDT](SSDT.md "SSDT")  [AML](AML.md "AML") |
| Tools/Libs |
| [ACPICA](ACPICA.md "ACPICA")  [uACPI](UACPI.md "UACPI")  [LAI](../../Uncategorized/LAI.md "LAI") |

**RSDT** (Root System Description Table) is a data structure used in the [ACPI](ACPI.md "ACPI") programming interface. This table contains pointers to all the other System Description Tables.

## Contents

* [1 Detecting the RSDT](#detecting-the-rsdt)
* [2 Validating the RSDT](#validating-the-rsdt)
* [3 Structure](#structure)
  + [3.1 Header fields](#header-fields)
    - [3.1.1 Signature](#signature)
    - [3.1.2 Length](#length)
    - [3.1.3 Checksum](#checksum)
  + [3.2 Other fields](#other-fields)
* [4 How to use](#how-to-use)
* [5 What can you find?](#what-can-you-find)
  + [5.1 Defined by ACPI](#defined-by-acpi)
  + [5.2 Reserved by ACPI](#reserved-by-acpi)
* [6 What's next?](#whats-next)

## Detecting the RSDT

To find the RSDT you need first to locate and check the [RSDP](RSDP.md "RSDP"), then use the RsdtPointer for ACPI Version < 2.0 an XsdtPointer for any other case.

The ACPI standards state that an OS that complies with ACPI version 2.0 or later should use the [XSDT](../../Uncategorized/XSDT.md "XSDT") instead of the RSDT, however I personally doubt that there is a difference on 80x86 computers. AFAIK the XSDT itself was introduced for Itanium's (IA-64) and other 64 bit computers where it's likely that the BIOS (and ACPI tables) are above 4 GB. On 80x86 it's likely that the RSDT and the XSDT both point to the same tables below 4 GB for compatibility reasons (it doesn't make sense to have 2 versions of the same tables) -- Brendan.

## Validating the RSDT

You only need to sum all the bytes in the table and compare the result to 0 (mod 0x100).

## Structure

The RSDT is the main System Description Table. However there are many kinds of SDT. All the SDT may be split into two parts. One (the header) which is common to all the SDT and another (data) which is different for each table.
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

A 8-bit checksum field of the whole table, inclusive of the header. All bytes of the table summed must be equal to 0 (mod 0x100). You should always do a checksum of the table before using it, even if you found the table linked by other tables.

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

In case you used RsdtPointer, the complete table structure is:

```asm
struct RSDT {
  struct ACPISDTHeader h;
  uint32_t PointerToOtherSDT[(h.Length - sizeof(h)) / 4];
};
```

If you instead used the XsdtPointer, then the table is:

```asm
struct XSDT {
  struct ACPISDTHeader h;
  uint64_t PointerToOtherSDT[(h.Length - sizeof(h)) / 8];
};
```markdown
## How to use

Well, suppose you want to find the [FADT](FADT.md "FADT"). The FADT, being a SDT has a ACPISDTHeader. It's signature is "FACP".
You may use this code:

```rust
void *findFACP(void *RootSDT)
{
    RSDT *rsdt = (RSDT *) RootSDT;
    int entries = (rsdt->h.Length - sizeof(rsdt->h)) / 4;

    for (int i = 0; i < entries; i++)
    {
        ACPISDTHeader *h = (ACPISDTHeader *) rsdt->PointerToOtherSDT[i];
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

* "APIC": Multiple APIC Description Table ([MADT](MADT.md "MADT"))
* "BERT": Boot Error Record Table ([BERT](https://wiki.osdev.org/index.php?title=BERT&action=edit&redlink=1 "BERT (page does not exist)"))
* "CPEP": Corrected Platform Error Polling Table ([CPEP](https://wiki.osdev.org/index.php?title=CPEP&action=edit&redlink=1 "CPEP (page does not exist)"))
* "DSDT": Differentiated System Description Table ([DSDT](DSDT.md "DSDT"))
* "ECDT": Embedded Controller Boot Resources Table ([ECDT](https://wiki.osdev.org/index.php?title=ECDT&action=edit&redlink=1 "ECDT (page does not exist)"))
* "EINJ": Error Injection Table ([EINJ](https://wiki.osdev.org/index.php?title=EINJ&action=edit&redlink=1 "EINJ (page does not exist)"))
* "ERST": Error Record Serialization Table ([ERST](https://wiki.osdev.org/index.php?title=ERST&action=edit&redlink=1 "ERST (page does not exist)"))
* "FACP": Fixed ACPI Description Table ([FADT](FADT.md "FADT"))
* "FACS": Firmware ACPI Control Structure ([FACS](https://wiki.osdev.org/index.php?title=FACS&action=edit&redlink=1 "FACS (page does not exist)"))
* "HEST": Hardware Error Source Table ([HEST](https://wiki.osdev.org/index.php?title=HEST&action=edit&redlink=1 "HEST (page does not exist)"))
* "MSCT": Maximum System Characteristics Table ([MSCT](https://wiki.osdev.org/index.php?title=MSCT&action=edit&redlink=1 "MSCT (page does not exist)"))
* "MPST": Memory Power State Table ([MPST](https://wiki.osdev.org/index.php?title=MPST&action=edit&redlink=1 "MPST (page does not exist)"))
* "OEMx": OEM Specific Information Tables (Any table with a signature beginning with "OEM" falls into this definition)
* "PMTT" Platform Memory Topology Table ([PMTT](https://wiki.osdev.org/index.php?title=PMTT&action=edit&redlink=1 "PMTT (page does not exist)"))
* "PSDT": Persistent System Description Table ([PSDT](https://wiki.osdev.org/index.php?title=PSDT&action=edit&redlink=1 "PSDT (page does not exist)"))
* "RASF": ACPI RAS Feature Table ([RASF](https://wiki.osdev.org/index.php?title=RASF&action=edit&redlink=1 "RASF (page does not exist)"))
* "RSDT": Root System Description Table (This wiki page; included for completeness)
* "SBST": Smart Battery Specification Table ([SBST](https://wiki.osdev.org/index.php?title=SBST&action=edit&redlink=1 "SBST (page does not exist)"))
* "SLIT": System Locality System Information Table ([SLIT](https://wiki.osdev.org/index.php?title=SLIT&action=edit&redlink=1 "SLIT (page does not exist)"))
* "SRAT": System Resource Affinity Table ([SRAT](../../Uncategorized/SRAT.md "SRAT"))
* "SSDT": Secondary System Description Table ([SSDT](SSDT.md "SSDT"))
* "XSDT": Extended System Description Table ([XSDT](../../Uncategorized/XSDT.md "XSDT"); 64-bit version of the RSDT)

### Reserved by ACPI

The ACPI specification maintains reservations for additional third party defined description tables. Each third party submitting a request for a reservation also maintains a specification for these tables, located on individual sites. See the ACPI spec ([[1]](http://www.acpi.info/spec50.htm)) for more information.

## What's next?

You should now parse each table pointed by the RSDT (Probably you will need only the [FADT](FADT.md "FADT"), the [SSDT](SSDT.md "SSDT") and the [MADT](MADT.md "MADT")). On multiprocessor systems, you should refer to the [SRAT](../../Uncategorized/SRAT.md "SRAT") and the [SLIT](https://wiki.osdev.org/index.php?title=SLIT&action=edit&redlink=1 "SLIT (page does not exist)") tables to obtain the NUMA (proximity domain in ACPI jargon) of each processor.

Retrieved from "<https://wiki.osdev.org/index.php?title=RSDT&oldid=28193>"
