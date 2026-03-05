---
title: "Turbo C"
date: "7 June 2024, at 13:41."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Turbo_C&action=edit) to it. |  |

|  |  |
| --- | --- |
| Turbo C | |
| **OS:** | DOS |

Turbo C (aka TC) is [Borland's](http://www.borland.com/) 16-bit C compiler. In OS development, it is only useful for developing real mode operating systems. TC normally compiles to a DOS .exe executable, but the generated code can be turned into a flat binary by [exe2bin](https://wiki.osdev.org/index.php?title=Exe2bin&action=edit&redlink=1 "Exe2bin (page does not exist)") if you compile with the -mt (model tiny) argument to the compiler, which makes the result position-independent.

## Make bug

If you're using Turbo C. There is a chance that the make program that comes in TC hangs indefinitely. To fix this it's necessary to create a makefile that does absolutely nothing. This only happens on Turbo C 2.01.

## Inline Assembly

Inline assembly works fine in Turbo C, but there are a few rules:

* You must compile from the command line
* You must own [TASM](../../Uncategorized/TASM.md "TASM") or pass -Exxx to the compiler
* Only intel syntax is accepted

-Exxx specifies an alternate assembler to use, eg. -Enasm.exe if you wanted to assemble with [NASM](../../Uncategorized/NASM.md "NASM").

Retrieved from "<https://wiki.osdev.org/index.php?title=Turbo_C&oldid=29111>"
