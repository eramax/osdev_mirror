---
title: "Segment Selector"
date: "22 November 2025, at 04:25."
---

A **Segment Selector** is a 16-bit binary data structure specific to the [IA-32](IA32_Architecture_Family.md "IA32 Architecture Family") and [x86-64](../Architecture/x86/X86-64.md "X86-64") architectures. It is used in **[Protected Mode](../Architecture/x86/Protected_Mode.md "Protected Mode")** and **[Long Mode](../Architecture/x86_64/Long_Mode.md "Long Mode")**. Its value identifies a segment in either the **[Global Descriptor Table](../Architecture/x86/Global_Descriptor_Table.md "Global Descriptor Table")** or a **[Local Descriptor Table](../Architecture/x86/Local_Descriptor_Table.md "Local Descriptor Table")**. It contains three fields and is used in a variety of situations to interact with **[Segmentation](../Architecture/x86/Segmentation.md "Segmentation")**.

For more information, see **Section 3.4.2: Segment Selectors** and **Figure 3-6: Segment Selector** of the Intel Software Developer Manual, Volume 3-A.

## Segment Selector

Segment Selector

| 15    3 | 2 | 1   0 |
| --- | --- | --- |
| **Index** | **TI** | **RPL** |

* **Index:** Bits 3-15 of the Index of the **GDT** or **LDT** entry referenced by the selector. *Since **[Segment Descriptors](../Architecture/x86/Global_Descriptor_Table.md "Global Descriptor Table")*** *are 8 bytes in length, the address calculated from the Index is always 8-byte aligned, and the lowest 3 bits of the Index are ignored by the hardware.*
* **TI:** Specifies which descriptor table to use. If clear (**0**) then the **GDT** is used, if set (**1**) then the current **LDT** is used.
* **RPL:** The requested **[Privilege Level](Security.md "Security")** of the selector, determines if the selector is valid during permission checks and may set execution or memory access privilege.

## Uses

**Segment Selectors** are used in a few locations, including:

* **[Segmentation Registers](../Architecture/x86/Segmentation.md "Segmentation")**
* The **[Interrupt Descriptor Table](../OS_Development_&_Theory/Interrupts/Interrupt_Descriptor_Table.md "Interrupt Descriptor Table")**
* The **[Task State Segment](../OS_Development_&_Theory/Processes_&_Threads/Task_State_Segment.md "Task State Segment")**

Retrieved from "<https://wiki.osdev.org/index.php?title=Segment_Selector&oldid=29767>"
