---
title: "Talk:Higher Half x86 Bare Bones (Backup)"
date: "27 December 2018, at 22:32."
---

## Contents

* [1 Where?](Higher_Half_x86_Bare_Bones_(Backup)_1.md)
* [2 Disputing](Higher_Half_x86_Bare_Bones_(Backup)_1.md)
* [3 NASM style is conflicting with the original Bare Bones tutorial](Higher_Half_x86_Bare_Bones_(Backup)_1.md)
* [4 Video memory offset](Higher_Half_x86_Bare_Bones_(Backup)_1.md)
* [5 NASM Higher Half Bare Bones](Higher_Half_x86_Bare_Bones_(Backup)_1.md)

## Where?

Where did this C kernel tutorial which I am seeing missing in several pages go to?
--[Frank](https://wiki.osdev.org/User:Frank "User:Frank") 22:20, 1 July 2007 (CDT)

:   I think it refers to the "C kernel [bare bones](Bare_bones.md "Bare bones") tutorial", which has been renamed a few times - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 09:25, 2 July 2007 (CDT)
:   Yes, that is what the links should be. That was messy editing on my part. Sorry. -[Jhawthorn](https://wiki.osdev.org/User:Jhawthorn "User:Jhawthorn") 14:40, 2 July 2007 (CDT)

Intrepid Ibex repositories have the 2.03 which is ok for this. Can someone check the hardy repos please? <- Someone posted in the middle of the article [Oros](https://wiki.osdev.org/User:Oros "User:Oros")

According to <http://forum.osdev.org/viewtopic.php?p=243327#p243327>, you do not need to substract KERNEL\_VIRTUAL\_BASE from \_loader . I deleted the \_loader symbol, used only loader, and it works fine for me

## Disputing

There are two obvious issues with this article. First, I needed to use ENTRY(\_loader) and not ENTRY(loader), that is I needed to use the virtual entry address. Attempting to do otherwise resulted in the GRUB error described in the page. Second, it is **not guaranteed** that GRUB will put the multiboot structure in the lower 4 MiB.

After these, I can see no mention about mapping only the kernel (and not the whole lower 4 MiB), setting permissions to .text, .data, .rodata, .bss, etc, or setting the WP bit.

[Glauxosdever](https://wiki.osdev.org/index.php?title=User:Glauxosdever&action=edit&redlink=1 "User:Glauxosdever (page does not exist)") 13:55, 3 June 2016 (CDT)

## NASM style is conflicting with the original Bare Bones tutorial

This 'tutorial' references the [Bare Bones](Bare_Bones.md "Bare Bones") section, but is not compatible because it is using NASM style assembly, while the original Bare Bones is using GAS/AT&T style assembly. I propose that the assembly code on this page is rewritten to be compatible with the original Bare Bones tutorial. Of course, there are a few issues with the code that need to be fixed first (see above).

[Basdp](https://wiki.osdev.org/index.php?title=User:Basdp&action=edit&redlink=1 "User:Basdp (page does not exist)") 04:12, 25 August 2016 (CDT)

There is a new tutorial being prepared in order to replace this.

[Glauxosdever](https://wiki.osdev.org/index.php?title=User:Glauxosdever&action=edit&redlink=1 "User:Glauxosdever (page does not exist)") 05:08, 25 August 2016 (CDT)

## Video memory offset

Using kernel.c from the [Bare Bones](Bare_Bones.md "Bare Bones") tutorial will fault when it reaches the terminal\_writestring() call because the tutorial's terminal driver does not account for the higher-half offset. I added a small point to the end of the tutorial to accommodate this. [Sigtau](https://wiki.osdev.org/index.php?title=User:Sigtau&action=edit&redlink=1 "User:Sigtau (page does not exist)") 00:50, 2 October 2016 (CDT)

## NASM Higher Half Bare Bones

The NASM Code here could (with updates, if needed/wanted) be linked in the normal HH Bare bones page like the NASM version of the Bare Bones assembly code.
--[Electrodeyt](https://wiki.osdev.org/index.php?title=User:Electrodeyt&action=edit&redlink=1 "User:Electrodeyt (page does not exist)") 15:17, 26 December 2018 (CST)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Higher_Half_x86_Bare_Bones_(Backup)&oldid=23156>"
