---
title: "Tool Comparison"
date: "19 April 2020, at 17:20."
---

This is a comparison of various operating system development tools.

## x86 Assemblers

|  | Syntax | | Output Format | | | | Instruction Set | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | [AT&T](../Development_Tools_&_Languages/Languages/Assembly.md "Assembly") | [Intel](../Development_Tools_&_Languages/Languages/Assembly.md "Assembly") | [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") | [a.out](../Architecture/x86/A.out.md "A.out") | [COFF](../Development_Tools_&_Languages/Formats/COFF.md "COFF") | flat | 16 bit | 32 bit | 64 bit |
| [GAS](GAS.md "GAS") | Yes | Yes[[1]](Tool_Comparison.md) | Yes | Yes | Yes | Yes | Yes[[2]](Tool_Comparison.md) | Yes | Yes[[3]](Tool_Comparison.md) |
| [NASM](NASM.md "NASM") | No | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes[[4]](Tool_Comparison.md) |
| [YASM](YASM.md "YASM") | Yes | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| [FASM](FASM.md "FASM") | No | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| [JWASM](JWASM.md "JWASM") | No | Yes | Yes | No | Yes | Yes | Yes | Yes | Yes |
| [MASM](MASM.md "MASM")[[5]](Tool_Comparison.md) | No | Yes | No | No | Yes | Yes | Yes | Yes | Yes[[6]](Tool_Comparison.md) |
| [Sol\_asm](Sol_asm.md "Sol asm") | No | Yes[[7]](Tool_Comparison.md) | Yes | No | n/a | Yes | Yes | Yes | Yes |
| [AS86](AS86.md "AS86") | No | Yes | No | No | No | Yes | Yes | Yes | No |
| [llvm-mc](../Development_Tools_&_Languages/Toolchain/LLVM.md "LLVM") | Yes | Yes | Yes | Yes | Yes | No | No | Yes | Yes |

* [↑](Tool_Comparison.md)  using the `.intel_syntax` directive. Several opcodes will still use the AT&T name.
* [↑](Tool_Comparison.md)  While GAS normally writes only "pure" 32-bit i386 code, it has [limited support](http://sourceware.org/binutils/docs/as/i386_002d16bit.html) for writing code to run in real mode or in 16-bit protected mode code segments.
* [↑](Tool_Comparison.md)  You have to choose the instruction set at compile time (of the assembler). GAS can not assemble for more than one operating mode at a time, i.e. you would need one GAS for 32bit and one GAS for 64bit if you'd want to mix those two.
* [↑](Tool_Comparison.md)  64-bit support is only available in NASM 2.x.
* [↑](Tool_Comparison.md)  64-bit support is only available in a separate executable, named ml64.
* [↑](Tool_Comparison.md)  Sol\_Asm uses its own syntax, which looks like the Intel syntax.

## Compilers

|  | Extensions | Output format | | | | | | | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Inline Assembly | [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") | [a.out](../Architecture/x86/A.out.md "A.out") | flat | [PE](../Development_Tools_&_Languages/Formats/PE.md "PE") | COFF | 16-bit code segments | 32-bit code segments | 64-bit code segments |
| [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") | Yes | Yes | Yes | Yes | Yes | Yes | ? | Yes | Yes |
| [Clang](../Development_Tools_&_Languages/Toolchain/LLVM.md "LLVM") | Yes | Yes | Yes | No | Yes | Yes | No | Yes | Yes |
| msvc | Yes | No | No | No[[8]](Tool_Comparison.md) | Yes | Yes | Version 4.X | Yes | Yes |
| icl | Yes | No | No | No | Yes | Yes | No | Yes | Yes |
| [Watcom](Watcom.md "Watcom") | Yes | No | No | No | Yes | Yes | Yes | Yes | Yes |
| [Smaller C](../Development_Tools_&_Languages/Languages/Smaller_C.md "Smaller C") | Yes | Yes | Yes | Yes | Yes | No | Yes (incl. huge & unreal mode(l)s)[[9]](Tool_Comparison.md) | Yes | No |

* [↑](Tool_Comparison.md)  Visual Studio can emit `.COM` files.
* [↑](Tool_Comparison.md)  Smaller C [wasn't really designed to properly support 16-bit and 64-bit CPUs](https://github.com/alexfru/SmallerC/pull/25#issuecomment-516694067%7C).

## Linkers

| Name | Input | | | | | Output | | | | | Flat Binary Images | Set Code Address | Library Support | Supports Debug Info | 32bit Code |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| OMF/ OBJ | Win32/ COFF | ELF | A.OUT | Others | Win32/ PE | Win32/ DLL | ELF | A.OUT | Others |
| [JLoc](JLoc.md "JLoc") | Yes |  |  |  |  | No | No | No | No | DOS/COM | Yes | Yes | No | OMF/OBJ | Yes |
| [ALink](ALink.md "ALink") | Yes | Yes | No | No | DJGPP/COFF | Yes | Yes | No | No | DOS/COM DOS/EXE | No | Yes | Yes | No | Yes |
| [LD](../Development_Tools_&_Languages/Toolchain/LD.md "LD") | Yes | Yes | Yes | Yes | DJGPP/COFF OMF/COFF | Yes | Yes | Yes | Yes | various | Yes | Yes | Yes | ECOFF DWARF STABS | Yes |
| [TLink](TLink.md "TLink") | Yes | Yes | No | No |  | Yes | Yes | No | No | DOS/EXE DOS/COM | No | Yes | Yes | OMF/OBJ | Yes |
| [Link](Link.md "Link") | Yes | Yes | No | No |  | Yes | Yes | No | No | DOS/EXE DOS/COM LE | No | Yes | Yes | CODEVIEW DWARF | Yes |
| [VAL](VAL.md "VAL") | Yes |  |  |  |  | No | No | No | No | DOS/EXE | No | No | No | Yes | No |
| [WLink](WLink.md "WLink") | Yes | Yes | Yes | No |  | Yes | Yes | Yes | No | DOS/EXE DOS/COM LE Pharlap Novell\_NLM Causeway QNX | Yes | Yes | Yes | WATCOM CODEVIEW DWARF | Yes |
| [smlrl](Smlrl.md "Smlrl") | No | No | Yes | No |  | Yes | No | Yes | Yes | DOS/COM DOS/EXE MACH-O | Yes | Yes | Yes | No | Yes |
| [LLD](../Development_Tools_&_Languages/Toolchain/LLVM.md "LLVM") |  | Yes | Yes |  |  |  |  |  |  |  |  |  | Yes |  | Yes |

Retrieved from "<https://wiki.osdev.org/index.php?title=Tool_Comparison&oldid=24610>"
