---
title: "Intel Advanced Encryption Standard New Instructions"
date: "7 June 2024, at 13:37."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Intel_Advanced_Encryption_Standard_New_Instructions&action=edit) to it. |  |

You'll find these instructions on any mid-tier Intel CPU since about 2010 and any AMD CPU since about 2011. Support for these is indicated by checking bit 25 in ecx after calling [CPUID](../Architecture/x86/CPUID.md "CPUID") with eax = 0x00000001.

## Contents

* [1 Overview](Intel_Advanced_Encryption_Standard_New_Instructions.md)
* [2 See Also](Intel_Advanced_Encryption_Standard_New_Instructions.md)
  + [2.1 Articles](Intel_Advanced_Encryption_Standard_New_Instructions.md)
  + [2.2 External Links](Intel_Advanced_Encryption_Standard_New_Instructions.md)

## Overview

| Instruction | Description |
| --- | --- |
| `AESENC` | encrypt a round |
| `AESENCLAST` | encrypt last round |
| `AESDEC` | decrypt a round |
| `AESDECLAST` | decrypt last round |
| `AESIMC` | AES inverse mix columns |
| `AESKEYGENASSIST` | used for key expansion |

## See Also

### Articles

* [AES instruction set](https://wikipedia.org/wiki/AES_instruction_set "wikipedia:AES instruction set")

### External Links

* [Intel Paper](https://software.intel.com/sites/default/files/article/165683/aes-wp-2012-09-22-v01.pdf), including C code samples
* [A blog post](http://tab.snarc.org/posts/technical/2012-04-12-aes-intrinsics.html) showing an example implementation using GCC's builtins

Retrieved from "<https://wiki.osdev.org/index.php?title=Intel_Advanced_Encryption_Standard_New_Instructions&oldid=29083>"
