---
title: "Task State Segment"
date: "10 July 2023, at 02:49."
---

A **Task State Segment** (**TSS**) is a binary data structure specific to the [IA-32](IA32_Architecture_Family.md "IA32 Architecture Family") and [x86-64](../Architecture/x86/X86-64.md "X86-64") architectures. It holds information about a task. In **[Protected Mode](../Architecture/x86/Protected_Mode.md "Protected Mode")** the **TSS** is primarily suited for **[Hardware Task Switching](../OS_Development_&_Theory/Processes_&_Threads/Context_Switching.md "Context Switching")**, where each individual **Task** has its own **TSS**. For use in [software multitasking](../OS_Development_&_Theory/Processes_&_Threads/Context_Switching.md "Context Switching"), one or two are also generally used, as they allow for entering **Ring 0** code after an interrupt. In **[Long Mode](../Architecture/x86_64/Long_Mode.md "Long Mode")**, the **TSS** has a separate structure and is used to change the **Stack Pointer** after an interrupt or permission level change. You'll have to update the **TSS** yourself in the multitasking function, as it apparently does not save registers automatically.

## Contents

* [1 Protected Mode](#protected-mode)
* [2 Long Mode](#long-mode)
* [3 TSS in software multitasking](#tss-in-software-multitasking)
* [4 See Also](#see-also)
  + [4.1 Articles](#articles)
  + [4.2 Forum Threads](#forum-threads)
  + [4.3 External Links](#external-links)

## Protected Mode

For its use in hardware task switching, a **TSS** contains a program's state, including **[General Purpose Registers](../Architecture/x86/CPU_Registers_x86.md "CPU Registers x86")**, **[Segment Selectors](Segment_Selector.md "Segment Selector")**, the **[Instruction Pointer](../Architecture/x86/CPU_Registers_x86.md "CPU Registers x86")**, the **[EFLAGS Register](../Architecture/x86/CPU_Registers_x86.md "CPU Registers x86")** and **[Control Register 3](../Architecture/x86/CPU_Registers_x86.md "CPU Registers x86")**. It contains certain other fields described below.

| 0x3 | 0x2 | 0x1 | 0x0 | Offset |
| --- | --- | --- | --- | --- |
| **SSP** | | | | 0x68 |
| **IOPB** | | Reserved | | 0x64 |
| Reserved | | **LDTR** | | 0x60 |
| Reserved | | **GS** | | 0x5C |
| Reserved | | **FS** | | 0x58 |
| Reserved | | **DS** | | 0x54 |
| Reserved | | **SS** | | 0x50 |
| Reserved | | **CS** | | 0x4C |
| Reserved | | **ES** | | 0x48 |
| **EDI** | | | | 0x44 |
| **ESI** | | | | 0x40 |
| **EBP** | | | | 0x3C |
| **ESP** | | | | 0x38 |
| **EBX** | | | | 0x34 |
| **EDX** | | | | 0x30 |
| **ECX** | | | | 0x2C |
| **EAX** | | | | 0x28 |
| **EFLAGS** | | | | 0x24 |
| **EIP** | | | | 0x20 |
| **CR3** | | | | 0x1C |
| Reserved | | **SS2** | | 0x18 |
| **ESP2** | | | | 0x14 |
| Reserved | | **SS1** | | 0x10 |
| **ESP1** | | | | 0x0C |
| Reserved | | **SS0** | | 0x08 |
| **ESP0** | | | | 0x04 |
| Reserved | | **LINK** | | 0x00 |

* **LINK:** Previous Task Link Field. Contains the **Segment Selector** for the **TSS** of the previous task.
* **SS0, SS1, SS2:** The **Segment Selectors** used to load the stack when a privilege level change occurs from a lower privilege level to a higher one.
* **ESP0, ESP1, ESP2:** The **Stack Pointers** used to load the stack when a privilege level change occurs from a lower privilege level to a higher one.
* **IOPB:** I/O Map Base Address Field. Contains a 16-bit offset from the base of the **TSS** to the **I/O Permission Bit Map**.
* **SSP:** Shadow Stack Pointer.

## Long Mode

In **[Long Mode](../Architecture/x86_64/Long_Mode.md "Long Mode")**, the **TSS** does not store information on a task's execution state, instead it is used to store the **Interrupt Stack Table**.

| 0x3 | 0x2 | 0x1 | 0x0 | Offset |
| --- | --- | --- | --- | --- |
| **IOPB** | | Reserved | | 0x64 |
| Reserved | | | | 0x60 |
| Reserved | | | | 0x5C |
| **IST7** (High) | | | | 0x58 |
| **IST7** (Low) | | | | 0x54 |
| **IST6** (High) | | | | 0x50 |
| **IST6** (Low) | | | | 0x4C |
| **IST5** (High) | | | | 0x48 |
| **IST5** (Low) | | | | 0x44 |
| **IST4** (High) | | | | 0x40 |
| **IST4** (Low) | | | | 0x3C |
| **IST3** (High) | | | | 0x38 |
| **IST3** (Low) | | | | 0x34 |
| **IST2** (High) | | | | 0x30 |
| **IST2** (Low) | | | | 0x2C |
| **IST1** (High) | | | | 0x28 |
| **IST1** (Low) | | | | 0x24 |
| Reserved | | | | 0x20 |
| Reserved | | | | 0x1C |
| **RSP2** (High) | | | | 0x18 |
| **RSP2** (Low) | | | | 0x14 |
| **RSP1** (High) | | | | 0x10 |
| **RSP1** (Low) | | | | 0x0C |
| **RSP0** (High) | | | | 0x08 |
| **RSP0** (Low) | | | | 0x04 |
| Reserved | | | | 0x00 |

* **RSP0, RSP1, RSP2:** The **Stack Pointers** used to load the stack when a privilege level change occurs from a lower privilege level to a higher one.
* **IST#:** Interrupt Stack Table. The **Stack Pointers** used to load the stack when an entry in the **[Interrupt Descriptor Table](../OS_Development_&_Theory/Interrupts/Interrupt_Descriptor_Table.md "Interrupt Descriptor Table")** has an **IST** value other than 0.
* **IOPB:** I/O Map Base Address Field. Contains a 16-bit offset from the base of the **TSS** to the **I/O Permission Bit Map**.

## TSS in software multitasking

For each CPU which executes processes possibly wanting to do system calls via interrupts, one TSS is required. The only interesting fields are SS0 and ESP0. Whenever a system call occurs, the CPU gets the SS0 and ESP0-value in its TSS and assigns the stack-pointer to it. So one or more kernel-stacks need to be set up for processes doing system calls. Be aware that a thread's/process' time-slice may end during a system call, passing control to another thread/process which may as well perform a system call, ending up in the same stack. Solutions are to create a private kernel-stack for each thread/process and re-assign esp0 at any task-switch or to disable scheduling during a system-call (see also [Kernel Multitasking](../OS_Development_&_Theory/Processes_&_Threads/Kernel_Multitasking.md "Kernel Multitasking")).

Setting up a TSS is straight-forward. An entry in the [Global Descriptor Table](../Architecture/x86/Global_Descriptor_Table.md "Global Descriptor Table") is needed (see also the [GDT Tutorial](../Misc_&_Community/Tutorials/GDT_Tutorial.md "GDT Tutorial")), specifying the TSS' address as "base", TSS' size as "limit", 0x89 (Present|Executable|Accessed) as "access byte" and 0x40 (Size-bit) as "flags".
In the TSS itself, the members "SS0", "ESP0" and "IOPB offset" are to be set:

* SS0 gets the kernel datasegment descriptor (e.g. 0x10 if the third entry in your GDT describes your kernel's data)
* ESP0 gets the value the stack-pointer shall get at a system call
* IOPB may get the value sizeof(TSS) (which is 104) if you don't plan to use this io-bitmap further (according to mystran in <http://forum.osdev.org/viewtopic.php?t=13678>)

The actual loading of the TSS must take place in protected mode and after the GDT has been loaded. The loading is simple as:

```asm
mov ax, 0x??  ;The descriptor of the TSS in the GDT (e.g. 0x28 if the sixths entry in your GDT describes your TSS)
ltr ax        ;The actual load
```

## See Also

### Articles

* [GDT Tutorial](../Misc_&_Community/Tutorials/GDT_Tutorial.md "GDT Tutorial")
* [System Calls](System_Calls.md "System Calls")
* [Getting to Ring 3](Getting_to_Ring_3.md "Getting to Ring 3")

### Forum Threads

* [Do I need a TSS?](http://forum.osdev.org/viewtopic.php?t=13678 "topic:13678")

### External Links

* [Task State Segment](https://wikipedia.org/wiki/Task_State_Segment "wikipedia:Task State Segment") on Wikipedia

Retrieved from "<https://wiki.osdev.org/index.php?title=Task_State_Segment&oldid=28134>"
