---
title: "Talk:System Calls"
date: "16 November 2025, at 13:49."
---

## Syscall/Sysret

I noticed this on the page:
"A similar instruction pair has been created by AMD: Syscall/Sysret. However the behaviour of these instructions are different from Intel's."

This is not entirely correct. AMD and Intel both have Sysenter and Sysexit. In long mode on an AMD 64 bit processor, you must use Syscall/Sysret, but in legacy mode (not compatibility) either will work. I haven't looked up how this works on an intel machine. I assume it's similar for long mode as the MSRs required to configure Sysenter/Sysexit only leave room for 32 bit addresses.

--[Speal](https://wiki.osdev.org/User:Speal "User:Speal") 09:11, 20 February 2008 (CST)

:   I fail to see why that argument makes that line of text on the page incorrect. Intel introduced sysenter/sysexit. AMD introduced syscall/sysret. Both share the goal of getting in and out of kernel mode as fast as possible. Only the way it is done differs. That both may or may not be implemented on one processor isn't at all the point that's being made, no? - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 16:24, 20 February 2008 (CST)

:   :   The text seems to suggest that AMD doesn't have sysenter/sysexit, which is not true. The distinction is important since sysenter/sysexit don't work in long mode. I'd be willing to draft an addition for the syscall/sysret use in long mode in the next few days. --[Speal](https://wiki.osdev.org/User:Speal "User:Speal") 20:34, 20 February 2008 (CST)

Are you going to include argument passing methods? Such as using the stack, or registers, etc etc
--[Earlz](https://wiki.osdev.org/User:Earlz "User:Earlz") 14:02, 9 April 2009 (UTC)

Note about read() vs write() being used to stop kernel structures: read() provides a userspace controlled pointer to which the kernel writes data, write() provides a userspace controlled pointer from which the kernel reads data. Therefore a pointer check failure on write() can not be used to overwrite kernel data, but a pointer check failure on read() can.

[Dormito](https://wiki.osdev.org/index.php?title=User:Dormito&action=edit&redlink=1 "User:Dormito (page does not exist)") 16:39, 16 February 2021 (CST)

## "The most common way to implement system calls is using a software interrupt."

This might have been true when it was written, but most architectures seems to provide dedicated instructions now:

* sysenter/sysexit in x86 protected mode
* syscall/sysret in x86 long mode
* ecall in RISC-V
* syscall in MIPS

ARM still uses software interrupts, apparently (swi).

[Demindiro](https://wiki.osdev.org/User:Demindiro "User:Demindiro") ([talk](https://wiki.osdev.org/index.php?title=User_talk:Demindiro&action=edit&redlink=1 "User talk:Demindiro (page does not exist)")) 13:49, 16 November 2025 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:System_Calls&oldid=29764>"
