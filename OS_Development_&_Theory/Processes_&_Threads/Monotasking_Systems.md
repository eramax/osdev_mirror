---
title: "Monotasking Systems"
date: "6 March 2011, at 09:09."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Monotasking_Systems&action=edit) to it. |  |

Monotasking systems, also referred to as single-tasking systems, are operating systems in which only one thread of execution is run at a given time. When an application is executed, it takes control of the whole computer, save for a 'resident' part of the OS which handles system calls and reloads the rest of the system when the application exits. Generally speaking, such systems have little or no protection against malicious software.

There are two forms of monotasking systems. The first form is where only one program can be running at once (DexOS is a perfect example), with the second form allowing multiple programs to be running simultaneously but only one program can be in focus at a time as a limitation of the user interface (early Unix systems, or imagine Linux with only one TTY device).

The canonical example of a monotasking operating system is MS-DOS, which falls in between the two forms. While not supporting multitasking directly, MS-DOS allows programs to terminate execution but does not mark the memory they exist in as usable (known as [Terminate and Stay Resident](https://en.wikipedia.org/wiki/Terminate_and_Stay_Resident)). Programs which TSR can be communicated with after they quit by devices and other programs.

While they are easier to design and write, monotasking operating systems are extremely limited. As a result, nearly all modern general-purpose OS designs are for [Multitasking Systems](Multitasking_Systems.md "Multitasking Systems").

Retrieved from "<https://wiki.osdev.org/index.php?title=Monotasking_Systems&oldid=11215>"
