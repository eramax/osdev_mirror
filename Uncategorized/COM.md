---
title: "COM"
date: "10 July 2023, at 20:37."
---

**This is about the executable format, not Microsoft's [Component Object Model](https://wiki.osdev.org/index.php?title=Component_Object_Model&action=edit&redlink=1 "Component Object Model (page does not exist)")**

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=COM&action=edit) to it. |  |

| [Executable Formats](../Development_Tools_&_Languages/Formats/Executable_Formats.md "Executable Formats") |
| --- |
| Microsoft |
| **16 bit:**  COM  [MZ](MZ.md "MZ")  [NE](NE.md "NE")  **Mixed (16/32 bit):**  [LE](LE.md "LE")  **32/64 bit:**  [PE](../Development_Tools_&_Languages/Formats/PE.md "PE")  [COFF](../Development_Tools_&_Languages/Formats/COFF.md "COFF") |
| \*nix |
| [a.out](../Architecture/x86/A.out.md "A.out")  [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") |
| Apple |
| [Mach-O](../Development_Tools_&_Languages/Formats/Mach-O.md "Mach-O") |

## Contents

* [1 COM Files](#com-files)
  + [1.1 Introduction](#introduction)
  + [1.2 Loading](#loading)
* [2 See also](#see-also)
  + [2.1 Executables](#executables)
    - [2.1.1 16 bit](#16-bit)
    - [2.1.2 32 bit](#32-bit)

## COM Files

### Introduction

COM files are extremely simple executable files. They are useful for loading programs without complications like relocating symbols, reading file headers, etc. However, their simplicity can make their usefulness limited, so you may want to support something more complex but useful, like [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF"), once your OS is advanced.

COM files were used by MS-DOS. They are raw binaries, meaning there is no header data. Also, COM files are restricted to the size of one segment (a real-address mode segment, 64kb), minus 256 bytes. When a COM file is loaded, it is assumed that all code and data fits in one segment, and it is loaded to offset 0x100.

MS-DOS creates and stores an info structure starting at offset 0 and ending just before 0x100, called the Program Segment Prefix (PSP). The PSP is made just before starting the COM program. More info about the PSP can be found [here](https://web.archive.org/web/20061101031637/http://heim.ifi.uio.no/~stanisls/helppc/program_segment_prefix.html). PSP is only required for running DOS programs.

COM files usually terminate with a RET instruction. On DOS, the RET pops a empty word from the stack, which results in a interrupt 0x20 (DOS API Exit) being called.

### Loading

To load a COM file you need to load it to a low memory location, point ds and es to the start of the file with an 0x100 org, and jump to the start, with offset 0x100.

## See also

### Executables

#### 16 bit

* [MZ](MZ.md "MZ")
* [NE](NE.md "NE")

#### 32 bit

* [PE](../Development_Tools_&_Languages/Formats/PE.md "PE")

Retrieved from "<https://wiki.osdev.org/index.php?title=COM&oldid=28231>"
