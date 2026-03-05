---
title: "LD"
date: "15 January 2023, at 00:03."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=LD&action=edit) to it. |  |

|  |  |
| --- | --- |
| GNU Linker | |
| **Website:** | <http://www.gnu.org/software/binutils/> |

The **GNU Linker** (executable named 'ld') is part of the [binutils](Binutils.md "Binutils") package. It is the standard linker under Linux and other Unix-like operating systems. It supports most input and output formats in existence (through the use of libbfd), and it is reportedly the most flexible of the listed linkers.

## Contents

* [1 Features](#features)
* [2 Usage](#usage)
* [3 What about the LLVM Linker (lld)](#what-about-the-llvm-linker-lld)
* [4 See Also](#see-also)
  + [4.1 Articles](#articles)
  + [4.2 External Links](#external-links)

## Features

* Supports most known input formats (ELF, DJGPP/COFF, Win32/COFF, a.out, etc)
* Supports most known output formats (ELF, Win32/PE, COFF, a.out etc).
* Supports creation of shared libraries.
* Provides full control over the generated output file, through the flexible [Linker Script](Linker_Scripts.md "Linker Scripts") language.
* Can create flat binary files.
* Can specify code/data addresses, with separate load and execution addresses (vital for a higher half kernel).
* Supports DWARF, ECOFF and STABS debugging information.
* Free software under the GPL version 3.

## Usage

ld does not create shared libraries by itself. You have to give the proper flags to the compiler so that it can generate position-independent code (note that this is talking about ELF shared libraries only).

ld is able to link while keeping relocations in your final object (called the 'incremental link'), and it also can leave unresolved symbols if instructed to do so.

You might also want to check out [ar](../../Uncategorized/Ar.md "Ar"), a static-link library companion for ld.

## What about the LLVM Linker (lld)

LLD is meant to be a drop-in replacement for LD (from the GNU binutils). You should decide which linker you want to support at the start of your project because switching linkers later could take a lot of effort and head scratches. In general, however, it should be perfectly fine to use. While it is faster, it generally has fewer options.

## See Also

### Articles

* [Object Files](../../Uncategorized/Object_Files.md "Object Files")
* [Tool Comparison](../../Uncategorized/Tool_Comparison.md "Tool Comparison")
* [Linker Scripts](Linker_Scripts.md "Linker Scripts")
* [GNU linker](https://wikipedia.org/wiki/GNU_linker "wikipedia:GNU linker") - Wikipedia

### External Links

* [GNU ld official manual](https://sourceware.org/binutils/docs/ld/)

Retrieved from "<https://wiki.osdev.org/index.php?title=LD&oldid=27591>"
