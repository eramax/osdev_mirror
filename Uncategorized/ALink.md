---
title: "ALink"
date: "5 November 2015, at 07:29."
---

**ALink** (**Anthony's Linker**) is a linker written as a companion to [NASM](NASM.md "NASM"). Its aim to provide a free linker that supports NASM's output formats and supports some of the more popular executable formats. Its last release occurred in 2000.

## Contents

* [1 About](#about)
  + [1.1 Advantages](#advantages)
  + [1.2 Disadvantages](#disadvantages)
* [2 See Also](#see-also)
  + [2.1 External](#external)

## About

### Advantages

* Free
* Supports input formats OMF/OBJ, Win32/COFF objects
* Supports output as DOS/COM, DOS/EXE, Win32/PE
* Can build Win32/PE DLL files
* Can set the code address
* Supports .LIB (OBJ) library files

### Disadvantages

* Doesn't support flat binary images
* Strips debugging information
* Can't create [shared libraries](Shared_library.md "Shared library")

## See Also

### External

* [ALink's homepage](http://alink.sourceforge.net)
* [Updated ALink source code compatible with GCC 4.9](https://github.com/minxomat/alink)

Retrieved from "<https://wiki.osdev.org/index.php?title=ALink&oldid=18440>"
