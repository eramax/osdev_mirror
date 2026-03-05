---
title: "GAS"
date: "26 January 2017, at 21:05."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=GAS&action=edit) to it. |  |

|  |  |
| --- | --- |
| GNU Assembler | |
| **Website:** | <http://www.gnu.org/software/binutils/> |

The **GNU Assembler** (**GAS**, executable named 'as') is part of the [binutils](../Development_Tools_&_Languages/Toolchain/Binutils.md "Binutils") package. [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") generates [assembly](../Development_Tools_&_Languages/Languages/Assembly.md "Assembly") source code and automatically invokes GAS which assembles the code into machine code in an [object file](Object_Files.md "Object Files"). GCC allows developers to forward assembly directly to the assembler using inline assembly feature.

GAS is not *one* assembler, but a collection of assemblers - one for each of the platforms supported by GCC. They are very similar in their available options, their macro language, and so on. GAS provides a very solid and well-supported assembler that is fully integrated with the other GNU tools (implicit make rules, inline assembly from C/C++ sources, the ability to be called as gcc -o myfile.o myfile.s, the same assembly syntax used by all the tools).

## Contents

* [1 Usage](#usage)
  + [1.1 AT&T Syntax](#att-syntax)
  + [1.2 Intel Syntax Support](#intel-syntax-support)
* [2 See Also](#see-also)
  + [2.1 Articles](#articles)
  + [2.2 External Links](#external-links)

## Usage

### AT&T Syntax

The AT&T assembly syntax is traditional for Unix-like operating systems on the [x86](../Architecture/x86/X86.md "X86") and [x86-64](../Architecture/x86/X86-64.md "X86-64") platforms. The syntax is reminiscent of the original assembler format used in the original Unix operating system. The operand order for instructions is source and then destination. The assembly language is unambiguous as registers must be prefixed with a % character and constants must be prefixed with the $ character.

### Intel Syntax Support

Up until v2.10 of binutils, GAS supported only the AT&T syntax for [x86](../Architecture/x86/X86.md "X86") and [x86-64](../Architecture/x86/X86-64.md "X86-64"), which differs significantly from the Intel syntax used by virtually every other assembler. Today, GAS supports both syntax sets (.intel\_syntax and the default .att\_syntax), and even allows disabling the otherwise mandatory operand prefixes '%' or '$' (...\_syntax noprefix). There *are* some pitfalls - several FP opcodes suffer from a reverse operand ordering that is bound to stay in there for compatibility reasons, .intel\_syntax generates less optimized opcodes on occasion (try mov'ing to %si...).

It is generally discouraged to use the support for Intel Syntax because it can subtly and surprisingly different than the real Intel Syntax found in other assemblers. [A different assembler](Tool_Comparison.md "Tool Comparison") should be considered if Intel Syntax is desired.

## See Also

### Articles

* [Assembly](../Development_Tools_&_Languages/Languages/Assembly.md "Assembly")
* [Tool Comparison](Tool_Comparison.md "Tool Comparison")
* [GNU Assembler](https://wikipedia.org/wiki/GNU_Assembler "wikipedia:GNU Assembler") - Wikipedia
* [GAS Syntax](https://en.wikibooks.org/wiki/X86_Assembly/GAS_Syntax "wikibooks:X86 Assembly/GAS Syntax") - Wikibook

### External Links

* [GNU as official manual](https://sourceware.org/binutils/docs/as/)

Retrieved from "<https://wiki.osdev.org/index.php?title=GAS&oldid=20294>"
