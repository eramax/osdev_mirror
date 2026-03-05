---
title: "Category talk:Hardware"
date: "20 December 2009, at 16:05."
---

## Revamp

Let me spam you guys first with an expansion of the hardware tree:

:   :   Category:Architectures|Architectures
    :   **[PowerPC](../../Architecture/Other_Architectures/PowerPC.md "PowerPC")**
    :   [X86](../../Architecture/x86/X86_1.md "Category:X86")

        :   **[AMD K6 WriteBack Optimisations](https://wiki.osdev.org/index.php?title=AMD_K6_WriteBack_Optimisations&action=edit&redlink=1 "AMD K6 WriteBack Optimisations (page does not exist)")**
        :   **[Bootloader](../../Booting_&_Firmware/Bootloaders/Bootloader.md "Bootloader")**
        :   **[CPU Bugs](../../Uncategorized/CPU_Bugs.md "CPU Bugs")**
        :   Category:Operating Modes|Operating Modes

            :   Category:Protected Mode|Protected Mode

                :   **[Global Descriptor Table](../../Architecture/x86/Global_Descriptor_Table.md "Global Descriptor Table")**
                :   **[Interrupt Descriptor Table](../../OS_Development_&_Theory/Interrupts/Interrupt_Descriptor_Table.md "Interrupt Descriptor Table")**
                :   **[Protected Mode](../../Architecture/x86/Protected_Mode.md "Protected Mode")**
                :   **[Virtual 8086 Mode](../../Architecture/x86/Virtual_8086_Mode.md "Virtual 8086 Mode")**
                :   **[Virtual Monitor](../../Uncategorized/Virtual_Monitor.md "Virtual Monitor")**
            :   Category:Real Mode|Real Mode

                :   **[Interrupt Vector Table](../../OS_Development_&_Theory/Interrupts/Interrupt_Vector_Table.md "Interrupt Vector Table")**
                :   **[Real Mode](../../Architecture/x86/Real_Mode.md "Real Mode")**
            :   **[Unreal Mode](../../Architecture/x86/Unreal_Mode.md "Unreal Mode")**
        :   **Category:System Initialization (x86)|System Initialization (x86)**

            :   **[MBR (x86)](../../Uncategorized/MBR_(x86).md "MBR (x86)")**
        :   **Tutorial:GDT**
        :   Category:X86 Instructions|X86 Instructions

            :   **[CLI](../../Uncategorized/CLI.md "CLI")**
            :   **[CPUID](../../Architecture/x86/CPUID.md "CPUID")**
            :   **[INT](../../Uncategorized/INT.md "INT")**
            :   **INVLPG**
            :   **STI**
            :   **XCHG**
        :   **[X86-64](../../Architecture/x86/X86-64.md "X86-64")**
:   **[BIOS](../../Booting_&_Firmware/Firmware/BIOS.md "BIOS")**
:   Category:CPU|CPU

    :   **[AMD K6 WriteBack Optimisations](https://wiki.osdev.org/index.php?title=AMD_K6_WriteBack_Optimisations&action=edit&redlink=1 "AMD K6 WriteBack Optimisations (page does not exist)")**
    :   **[CPU Bugs](../../Uncategorized/CPU_Bugs.md "CPU Bugs")**
    :   **[Detecting CPU Speed](../../Uncategorized/Detecting_CPU_Speed.md "Detecting CPU Speed")**
    :   **[X86-64](../../Architecture/x86/X86-64.md "X86-64")**
:   Category:HardwareComm|HardwareComm

    :   **[3c556](../../Uncategorized/3c556.md "3c556")**
    :   **[Ne2000](../Network/Ne2000.md "Ne2000")**
    :   **[Serial ports](Serial_ports.md "Serial ports")**
:   [Interrupts](../../OS_Development_&_Theory/Interrupts/Interrupts_2.md "Category:Interrupts")

    :   **[Interrupt Service Routines](../../OS_Development_&_Theory/Interrupts/Interrupt_Service_Routines.md "Interrupt Service Routines")**
    :   **[PIC](../../OS_Development_&_Theory/Interrupts/PIC.md "PIC")**
:   Category:Memory|Memory

    :   **[A20 Line](../../Architecture/x86/A20_Line.md "A20 Line")**
    :   **[CMOS](CMOS.md "CMOS")**
:   [Networking](../Network/Networking_1.md "Category:Networking")

    :   **[3c556](../../Uncategorized/3c556.md "3c556")**
    :   **[Ne2000](../Network/Ne2000.md "Ne2000")**
:   **[PCI](../Bus/PCI.md "PCI")**
:   Category:Peripheral Buses

    :   **[USB](../Bus/USB.md "USB")**
:   **[PIC](../../OS_Development_&_Theory/Interrupts/PIC.md "PIC")**
:   **Category:PowerManagement**

    :   **[ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI")**
    :   **[APM](../../Uncategorized/APM.md "APM")**
    :   **[RSDP](../../Booting_&_Firmware/ACPI/RSDP.md "RSDP")**
:   **[Programmable Interval Timer](../Timers/Programmable_Interval_Timer.md "Programmable Interval Timer")**
:   [Storage](../../Uncategorized/Storage_2.md "Category:Storage")

    :   **[ATA](https://wiki.osdev.org/ATA "ATA")**
    :   **[DMA](DMA.md "DMA")**
    :   **[Floppy Driver](../Storage/Floppy_Driver.md "Floppy Driver")**
    :   **[Storage](../../Uncategorized/Storage.md "Storage")**
:   [Video](../Video/Video.md "Category:Video")

    :   **[Text UI](../../Uncategorized/Text_UI.md "Text UI")**
    :   [VGA](../Video/VGA_1.md "Category:VGA")

        :   **[VGA Hardware](VGA_Hardware.md "VGA Hardware")**
        :   **[VGA Resources](../Video/VGA_Resources.md "VGA Resources")**

What I notice that there are a lot of topics out of place, topics in categories where they don't belong, duplicate categories, categories with same-named pages, single-topic categories, categories with a full article's contents, and naming inconsistencies: IMO one big mess.

Id like to propose a reorganisation of the category structure as well as some sort of manual of style related issues:
At the root, i'd suggest having only concrete devices and directly related standards. (most definately no theory related pages) Like the following:

:   Category:Architectures|Architectures
:   [Common Devices](../../Uncategorized/Common_Devices.md "Category:Common Devices") (motherboard resources, timers, RNGs, memory: DMA PIC PIT and APIC would go here)
:   Category:Communication|Communication (merge of hardwarecomm and networking)
:   Category:Input Devices|Input Devices (nonexistant, but useful. A good KBC article would go here)
:   Category:Peripheral Buses|Peripheral Buses
:   [Sound](Sound_1.md "Category:Sound") (nonexistant)
:   [Storage](../../Uncategorized/Storage_2.md "Category:Storage")
:   [Video](../Video/Video.md "Category:Video")

as subcategories, and either no topics, or a list of ALL devices (for allowing a quick lookup of a device being documented) for which some wikipedia magic could be useful?

For the architectures category:

:   X86 (category)

    :   Operating Modes (as category, containing only PM, RM, UM, v8086 mode as articles, no subs)
    :   Instructions (as category)
    :   all other x86-specific topics would go as normal articles here, as well as the articles under CPU

and similarly for other architectures

:   X86-64 (as category)

    :   [X86-64](../../Architecture/x86/X86-64.md "X86-64") (as article)
    :   ...
:   PowerPC (as category)

    :   [PowerPC](../../Architecture/Other_Architectures/PowerPC.md "PowerPC") (as article)
    :   ...

The philosophy behind this is that it should be consistent, and obvious. (a lot of subclasses from x86 have been removed, and other architectures get their own category for any future expansion).

For the remaining topics:
BIOS goes to X86 (possibly renamed as X86 BIOS)
Text UI goes to OS Theory.
ACPI and APM are a bit doubtful.

suggestions welcome

- [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 06:28, 20 January 2007 (CST)

Retrieved from "<https://wiki.osdev.org/index.php?title=Category_talk:Hardware&oldid=9479>"
