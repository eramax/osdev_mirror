---
title: "Smaller C"
date: "17 January 2026, at 16:52."
---

Smaller C is a simple and small single-pass C compiler, currently supporting most of the C language common between C89/ANSI C and C99 (minus some C89 and plus some C99 features). It generates code for the [x86](../../Architecture/x86/X86.md "X86") and [MIPS](../../Architecture/MIPS/MIPS.md "MIPS") architectures.

The compiler self-hosts on DOS, Windows, Linux and Mac OS X meaning it can compile under and for all four OSes and it may additionally be used to write bootloaders and other parts OS running in [Real Mode](../../Architecture/x86/Real_Mode.md "Real Mode"), [Virtual 8086 Mode](../../Architecture/x86/Virtual_8086_Mode.md "Virtual 8086 Mode"), [Unreal Mode](../../Architecture/x86/Unreal_Mode.md "Unreal Mode") and 32-bit [Protected Mode](../../Architecture/x86/Protected_Mode.md "Protected Mode").

With some work it should be possible to run Smaller C on any OS, starting by porting [NASM](../../Uncategorized/NASM.md "NASM"), [YASM](../../Uncategorized/YASM.md "YASM") or [FASM](../../Uncategorized/FASM.md "FASM") (FASM is probably easier) to the OS and then making appropriate changes in the Smaller C standard library to use that OS native system calls instead of those for DOS, Windows, Linux or Mac OS X.

The core compiler comes with a preprocessor, a linker and a compiler driver (the driver invokes the preprocessor, the core compiler, the assembler, and the linker and supports options similar to those of [GCC](../Toolchain/GCC.md "GCC")). The linker ([smlrl](../../Uncategorized/Smlrl.md "Smlrl")) can produce the following executable formats: [COM](../../Uncategorized/COM.md "COM"), [MZ](../../Uncategorized/MZ.md "MZ"), [PE](../Formats/PE.md "PE"), [ELF](../Formats/ELF.md "ELF"), [Mach-O](../Formats/Mach-O.md "Mach-O"), [a.out](../../Architecture/x86/A.out.md "A.out") and flat executables as well. The produced [COM](../../Uncategorized/COM.md "COM") and [MZ](../../Uncategorized/MZ.md "MZ") executables may be booted directly with [BootProg](../../Booting_&_Firmware/Boot/BootProg.md "BootProg").

The standard C library is work-in-progress and it's close to completion.

Smaller C can run on [RetroBSD](http://retrobsd.org/wiki/doku.php) on a [MIPS](../../Architecture/MIPS/MIPS_Overview.md "MIPS Overview") microcontroller, fitting into the 96KB of user memory.

## See Also

* [Unreal mode - Compiler Support - Smaller C](../../Architecture/x86/Unreal_Mode.md)
* [BootProg](../../Booting_&_Firmware/Boot/BootProg.md "BootProg")

### External Links

* [Smaller C project](https://github.com/alexfru/SmallerC)
* [Smaller C documentation](https://github.com/alexfru/SmallerC/wiki)
* [Discuss Smaller C](https://hackaday.io/project/5569-smaller-c)
* [FYSOS bootloader written for/with Smaller C](https://github.com/fysnet/FYSOS/tree/master/loader)

Retrieved from "<https://wiki.osdev.org/index.php?title=Smaller_C&oldid=29901>"
