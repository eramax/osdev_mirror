---
title: "Mono Lizzy"
date: "12 January 2026, at 17:11."
---

Lizzy prefers a single big kernel all compiled at once.

## Contents

* [1 Pro's & Con's](#pros-cons)
* [2 Going further than Lizzy](#going-further-than-lizzy)
* [3 Lizzy's bookshelf](#lizzys-bookshelf)
* [4 Lizzy's opponents position](#lizzys-opponents-position)
* [5 People and OSes related to Lizzy](#people-and-oses-related-to-lizzy)

## Pro's & Con's

Pro:

* Faster because there's no context switches between drivers and no [IPC](https://wiki.osdev.org/index.php?title=IPC&action=edit&redlink=1 "IPC (page does not exist)") overhead.

Con:

* Driver bugs may corrupt data in kernel space and/or cause panics. A buggy driver can bring down the entire kernel.
* Beginners may not realize they need to organize a [monolithic kernel](../OS_Development_&_Theory/OS_Design/Monolithic_kernel.md "Monolithic kernel") just as carefully as a [microkernel](../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel") if not more so
* All the drivers get loaded into memory at once; loading drivers at run-time requires an extra system
* Security: higher attack surface due to the amount of code running on kernel mode, with full privileges, compared to a [microkernel](../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel") for example.

## Going further than Lizzy

* Add a module system to your kernel so you can load drivers at run-time
* Add good IPC and a system to allow userspace programs to access certain hardware, giving you a hybrid kernel

Note that neither are necessarily good ideas. Monolithic or microkernel is a matter of choice, not rungs on the ladder to progress. A module system may seem more obviously good, but it depends how many drivers you have.

## Lizzy's bookshelf

[Lions' Commentary on UNIX 6th Edition, with Source Code](https://en.wikipedia.org/wiki/Lions%27_Commentary_on_UNIX_6th_Edition,_with_Source_Code) and other books on traditional Unix, Linux, and BSD kernel design. Unix v6 or xv6 source code, perhaps the source of some BSD.

## Lizzy's opponents position

Microkernel and similar (layered, modular).

See also the famous [Tanenbaum–Torvalds debate](https://en.wikipedia.org/wiki/Tanenbaum%E2%80%93Torvalds_debate)

## People and OSes related to Lizzy

* Linux
* BSD
* Unix v6
* xv6
* Linus Torvalds, the man behind Linux

*Not* Windows; that's a hybrid.

Retrieved from "<https://wiki.osdev.org/index.php?title=Mono_Lizzy&oldid=29884>"
