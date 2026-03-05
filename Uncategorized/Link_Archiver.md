---
title: "Link Archiver"
date: "22 July 2016, at 19:42."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Link_Archiver&action=edit) to it. |  |

|  |  |
| --- | --- |
| GNU Archiver | |
| **Website:** | <http://www.gnu.org/software/binutils/> |

GNU **ar** is a utility that archives a series of files and is part of the [binutils](../Development_Tools_&_Languages/Toolchain/Binutils.md "Binutils") package. It is used to take a group of files, and combine them all into one. This allows one to then compress, send, or most importantly and commonly, link the files into a program.

## Contents

* [1 Usage](Link_Archiver.md)
* [2 See Also](Link_Archiver.md)
  + [2.1 Articles](Link_Archiver.md)
  + [2.2 External Links](Link_Archiver.md)

## Usage

The tool itself is about as simple as its purpose. To archive a series of object files:

```
ar -rcs archive.a obj_fil1.o obj_fil2.o obj_fil3.o obj_fil4.o ... obj_filN.o
```

Then, to link against them:

```
cc example.c archive.a -o example.bin
```

**Important**: If you link other object files besides the library *archive.a*, take care that the *archive.a* is right behind these object files (or have it be the very last file in the list of files to link) - so the linker can resolve the one or other occurrence of a symbol which is covered by some member of the *archive.a* library.

## See Also

### Articles

* [binutils](../Development_Tools_&_Languages/Toolchain/Binutils.md "Binutils")
* [ld](../Development_Tools_&_Languages/Toolchain/LD.md "LD")

### External Links

* [GNU 'ar' online manual](https://sourceware.org/binutils/docs/binutils/ar.html#ar).

Retrieved from "<https://wiki.osdev.org/index.php?title=Link_Archiver&oldid=19525>"
