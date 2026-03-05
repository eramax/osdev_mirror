---
title: "Talk:Interrupt Descriptor Table"
date: "29 September 2025, at 21:52."
---

## Contents

* [1 Old content](Interrupt_Descriptor_Table_1.md)
* [2 Merge](Interrupt_Descriptor_Table_1.md)
* [3 64bit](Interrupt_Descriptor_Table_1.md)
* [4 Crappy Quality](Interrupt_Descriptor_Table_1.md)
* [5 What is the Storage Section field](Interrupt_Descriptor_Table_1.md)
* [6 \*should\* exceptions be trap gates??](Interrupt_Descriptor_Table_1.md)

## Old content

This used to be on the page. I replaced it with a C struct. It should be considered for re-inclusion at a later date.

```
Byte:
       +---------------+---------------+---------------+---------------+
   0   |  Offset 0:7   |  Offset 8:15  | Selector 0:7  | Selector 7:15 |
       +---------------+---------------+---------------+---------------+

       +---------------+-----+---------+---------------+---------------+
   4   |0 0 0 0 0 0 0 0|Flags|GateType | Offset 16:23  | Offset 24:31  |
       +---------------+-----+---------+---------------+---------------+
```

-[Jhawthorn](https://wiki.osdev.org/User:Jhawthorn "User:Jhawthorn") 17:11, 21 April 2007 (CDT)

## Merge

Since I copied the last details from [IDT2](https://wiki.osdev.org/index.php?title=IDT2&action=edit&redlink=1 "IDT2 (page does not exist)"), I think there are no reasons to keep the WIP and merge tags. Anybody having any objections? - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 05:41, 14 November 2007 (CST)

## 64bit

How are we doing 64bit info with articles like this? I'm reading up on initializing 64bit and such, and thought I might fill out some. --[Alboin](https://wiki.osdev.org/User:Alboin "User:Alboin") 20:32, 23 January 2008 (CST)

Personally I'd put it on a separate page and add links to navigate from the one to the other - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 01:45, 24 January 2008 (CST)

## Crappy Quality

Looking through this article, this appears to be nothing more than a massive pile of randomly sawn-together pieces of information. This needs some serious reordering, or even better, rework. I might look into doing this, however I can and will not guarantee this. -- [no92](https://wiki.osdev.org/User:No92 "User:No92") 10:51, 10 May 2017 (CDT)

## What is the Storage Section field

I looked into the latest IA32 System Programming Guide and the old 80386 programmer manual, none mention the Section Storage field. In both manuals, that field is just set to 0 and sort of "part" of the gate type field.

Where did that name come from? Was it just made up?

## \*should\* exceptions be trap gates??

The page advises exceptions should be trap gates, but the reasoning isn't fully explained. I'm not convinced that having hardware interrupts fire in the middle of handling an exception is actually desired behaviour

Per my own experiments (limited to QEMU), and unless I'm very much mistaken, on an x86 clearing the interrupt flag does NOT prevent exceptions from firing - only IRQs. (This means the parts about "disabling interrupts" are also slightly misleading) As such I see no reason why exceptions should be implemented as trap gates - if anything it should be the other way around, with IRQ handlers set as trap gates in order that the PIC can interrupt them in order of priority... [Invalidopcode](https://wiki.osdev.org/index.php?title=User:Invalidopcode&action=edit&redlink=1 "User:Invalidopcode (page does not exist)") ([talk](https://wiki.osdev.org/index.php?title=User_talk:Invalidopcode&action=edit&redlink=1 "User talk:Invalidopcode (page does not exist)")) 14:30, 14 September 2025 (UTC)

:   Hi [Invalidopcode](https://wiki.osdev.org/index.php?title=User:Invalidopcode&action=edit&redlink=1 "User:Invalidopcode (page does not exist)"), just to note that you'd posted the same question 3 times. I presume this was because they were awaiting moderation, so I've removed the duplicates. --[Bellezzasolo](https://wiki.osdev.org/User:Bellezzasolo "User:Bellezzasolo") ([talk](https://wiki.osdev.org/User_talk:Bellezzasolo "User talk:Bellezzasolo")) 07:42, 15 September 2025 (UTC)

Thanks Bellezzasolo, the error message was quite vague and I had no idea I was multiple posting! [Invalidopcode](https://wiki.osdev.org/index.php?title=User:Invalidopcode&action=edit&redlink=1 "User:Invalidopcode (page does not exist)") ([talk](https://wiki.osdev.org/index.php?title=User_talk:Invalidopcode&action=edit&redlink=1 "User talk:Invalidopcode (page does not exist)")) 21:52, 29 September 2025 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Interrupt_Descriptor_Table&oldid=29701>"
