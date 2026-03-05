---
title: "User:Bastl/Selector"
date: "3 July 2015, at 11:06."
---

Selectors are called the segment registers - CS, DS, ES, FS, GS - in protected mode, which are index registers holding an index pointer into a table (GDT, LDT), in other words holding indexes to a [Descriptor](Descriptor.md "Descriptor").

They look like this:

|  |  |  |
| --- | --- | --- |
| Name | Bit | Description |
| RPL | 0, 1 | Requested Privilege Level. The CPU checks these bits before any selector is changed. Also system calls can be executed in userspace (ring 3, [see this](https://en.wikipedia.org/wiki/Protection_ring)) without misfeasance using the ARPL (Adjust Requested Privilege Level) instruction. |
| TI | 2 | Table index; 0 = GDT, 1 = LDT |
| Index | 3..15 | Index to a [Descriptor](Descriptor.md "Descriptor") of the table. |

Retrieved from "<https://wiki.osdev.org/index.php?title=User:Bastl/Selector&oldid=18214>"
