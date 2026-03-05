---
title: "GCC"
date: "18 November 2022, at 21:23."
---

The GNU Compiler Collection (GCC) is a toolkit for compiling and assembling programs for a wide variety of platforms and languages. It is one of the core utilities in the Free Software Foundation's GNU Project.

While it is most closely associated with C and C++, it is in fact a suite of several compilers and their libraries. The newest version of GCC as of 2022-11-18 is version 12.2.0 which includes support for ANSI and K&R C, Objective-C, C++, Fortran, Go, D and Ada.

GCC is strongly supported on POSIX compliant platforms but has also been ported to other operating systems such as Windows. GCC also includes support for targeting many different CPU architectures including [X86](../../Architecture/x86/X86.md "X86"), [X86-64](../../Architecture/x86/X86-64.md "X86-64"), [IA-64](../../Architecture/Other_Architectures/IA-64.md "IA-64"), [Alpha](../../Architecture/Other_Architectures/Alpha.md "Alpha"), [SPARC](../../Architecture/Other_Architectures/Sparc_Overview.md "Sparc Overview"), [MIPS](../../Architecture/MIPS/MIPS_Overview.md "MIPS Overview"),  [PowerPC](../../Architecture/Other_Architectures/PowerPC_Overview.md "PowerPC Overview"), and [ARM](../../Architecture/ARM/ARM_Overview.md "ARM Overview").

## Contents

* [1 OS Development with GCC](#os-development-with-gcc)
  + [1.1 Building GCC](#building-gcc)
  + [1.2 Creating a GCC Cross-Compiler](#creating-a-gcc-cross-compiler)
  + [1.3 OS-Specific Toolchain](#os-specific-toolchain)
  + [1.4 Hosted GCC Cross-Compiler](#hosted-gcc-cross-compiler)
  + [1.5 Porting GCC](#porting-gcc)
* [2 GCC on other systems](#gcc-on-other-systems)
* [3 See Also](#see-also)
  + [3.1 Articles](#articles)
  + [3.2 Threads](#threads)
  + [3.3 External Links](#external-links)

## OS Development with GCC

Although other compilers can be used for OS development, OS developers are encouraged to use one of GCC derivatives.

You need a [cross-compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler") to compile your operating system, as it will otherwise assume you are building programs for your current operating system, when it really is doing something else.

### Building GCC

:   *Main article:* [Building GCC](Building_GCC.md "Building GCC")

It is worth getting the newest release of GCC and installing it as your system compiler and occasionally upgrading it. It will also help bootstrap a proper cross-compiler.

### Creating a GCC Cross-Compiler

:   *Main article:* [GCC Cross-Compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler")

It is easy and takes a few moments to build a cross-compiler that targets your operating system. It may take a while to build it on slower computers, but you only need to do it once, and you save all the time you would otherwise spend on "fixing" the completely imaginary problems you would encounter otherwise. Later on, when you start building a user-space for your operating system, it is worth creating an [OS Specific Toolchain](OS_Specific_Toolchain.md "OS Specific Toolchain") for absolute control of the compiler and to easy compiling user-space programs.

### OS-Specific Toolchain

:   *Main article:* [OS Specific Toolchain](OS_Specific_Toolchain.md "OS Specific Toolchain")

Once you begin adding a user-space, it's worth setting up a toolchain that understands your operating system and how to produce programs for it. This is the first task when you begin porting GCC.

### Hosted GCC Cross-Compiler

:   *Main article:* [Hosted GCC Cross-Compiler](Hosted_GCC_Cross-Compiler.md "Hosted GCC Cross-Compiler")

This tutorial finishes your OS Specific Toolchain by building it with user-space support.

### Porting GCC

:   *Main article:* [Porting GCC to your OS](Porting_GCC_to_your_OS.md "Porting GCC to your OS")

You will most certainly want to port GCC if you wish to go self-hosting. It's a bunch of work, but it's not that terribly bad when your operating system becomes ready.

## GCC on other systems

GCC comes installed by default on virtually every Unix system. It has also been ported to Windows and other operating systems:

* [MinGW](../../Uncategorized/MinGW.md "MinGW") is a port of the GNU environment for Windows.
* [Cygwin](../../Uncategorized/Cygwin.md "Cygwin") is the choice of most forum members under Windows, hence it is likely to be easier to get help.
* [DJGPP](../../Uncategorized/DJGPP.md "DJGPP") is an old port of GCC to DOS and can be used under Windows. Using DJGPP is discouraged.

## See Also

### Articles

* [LCC](https://wiki.osdev.org/index.php?title=LCC&action=edit&redlink=1 "LCC (page does not exist)")
* [Tool Comparison](../../Uncategorized/Tool_Comparison.md "Tool Comparison")
* [Inline Assembly](../Languages/Inline_assembly.md "Inline Assembly")
* [libgcc](../../Uncategorized/Libgcc.md "Libgcc")

### Threads

### External Links

* [Free Software Foundation](https://www.fsf.org/)
* [GNU Compiler Collection](https://wikipedia.org/wiki/GNU_Compiler_Collection "wikipedia:GNU Compiler Collection") on Wikipedia
* [GCC Homepage](https://gcc.gnu.org/)

Retrieved from "<https://wiki.osdev.org/index.php?title=GCC&oldid=27491>"
