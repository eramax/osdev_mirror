---
title: "C Library"
date: "16 January 2026, at 23:26."
---

The C standard library provides string manipulation (string.h), basic I/O (stdio.h), memory allocation (stdlib.h), and other basic functionality to [C](../Development_Tools_&_Languages/Languages/C.md "C") programs. The interface is described in the C standard, with further additions described in [POSIX](https://wiki.osdev.org/index.php?title=POSIX&action=edit&redlink=1 "POSIX (page does not exist)") as well as vendor extensions. On Unix platforms, the library is named libc and is linked automatically into every executable.

You need a C standard library implementation with the necessary features to run C programs on your operating system. [C++](../Development_Tools_&_Languages/Languages/C++.md "C++") programs can usually use the C standard library as well and the [C++](../Development_Tools_&_Languages/Languages/C++.md "C++") implementation is normally built on top of libc. It is possible to use the C standard interface in a kernel if the library implementation supports this.

## Contents

* [1 Freestanding and Hosted](#freestanding-and-hosted)
* [2 Implementations](#implementations)
  + [2.1 MyOS libc](#myos-libc)
  + [2.2 Glibc](Libc.md)
  + [2.3 Musl](Libc.md)
  + [2.4 Newlib](Libc.md)
  + [2.5 PDCLib](Libc.md)
  + [2.6 uClibc](Libc.md)
  + [2.7 Diet Libc](Libc.md)
  + [2.8 Google's Bionic](Libc.md)
  + [2.9 Sortix Libc](Libc.md)
  + [2.10 Libc11](Libc.md)
  + [2.11 mlibc](Libc.md)
  + [2.12 PDPCLIB](Libc.md)
* [3 Standards](#standards)
  + [3.1 Specification Stores](#specification-stores)
  + [3.2 Specifications](#specifications)
* [4 Literature](#literature)

## Freestanding and Hosted

There are two flavors of the C compilation environment: Hosted, where the standard library is available; and freestanding, where only a few headers are usable that contains only defines and types. The hosted environment is meant for user-space programming while freestanding is meant for kernel programming. The hosted environment is default, but you can switch to the freestanding by passing -ffreestanding to your compiler.

The \_\_STDC\_HOSTED\_\_ macro expands to 1 on hosted implementations, or 0 on freestanding ones. The freestanding headers are: <float.h>, <iso646.h>, <limits.h>, <stdalign.h>, <stdarg.h>, <stdbool.h>, <stddef.h>, <stdint.h>, and <stdnoreturn.h>. You should be familiar with these headers as they contain useful declarations you shouldn't do yourself. GCC also comes with additional freestanding headers for [CPUID](../Architecture/x86/CPUID.md "CPUID"), [SSE](SSE.md "SSE") and such.

## Implementations

There are several open-source C library packages available, and using one may be a viable solution for you. All of them will require some degree of modification to suit your needs.

There is a [comparison table](http://www.etalabs.net/compare_libcs.html) of some of these.

### MyOS libc

:   *Main article:* [Creating a C Library](../Development_Tools_&_Languages/Languages/Creating_a_C_Library.md "Creating a C Library")

One of the more obvious solutions is to roll your own. You can get seamless integration with your kernel and the rest of the operating system, without portability layers. You also get the ability to progress with function implementations in step with the hardware functionality you add to your kernel. You can effectively write the standard and append custom interfaces to be available to all apps. It is also the one and only option if you happen to be one of the purists out there. It also serves as quite the learning experience.

On the other hand, writing your own C library takes a lot of time. Using an existing version lets you spend more time working on your own kernel. In addition, there are a great many caveats hidden in the C language specification, and it's exceedingly easy to write a non-compliant implementation that will cause unexpected issues later on when porting third-party software to your OS. Even if your C library is totally compliant, you might still run into issues trying to port third-party software with dependencies on glibc's quirks.

Here are some existing C libraries for you to pursue:

### [Glibc](https://www.gnu.org/software/libc/)

* GPL license
* Should be absolutely complete (even has all the bloat)
* Supports almost every architecture
* Generates large programs
* Is not written with anything other than Linux in mind, making it a hard port.

### [Musl](http://musl.libc.org/)

* MIT license
* No kernel portability layer, uses the Linux system calls directly. You can add your own layer between musl and the kernel to translate Linux system calls into native system calls, which is the method used by [midipix](http://midipix.org).
* A full set of math and printf functions
* Support for about 1200 functions
* Many system calls needs to be implemented as it assumes you are a full Linux

### [Newlib](https://sourceware.org/newlib/)

* The license is unrestricted (not GPL or LGPL), but each file likely has a different copyright notice.
* Requires threading, so is more appropriate for a runtime library
* About 400 functions supported

### [PDCLib](https://rootdirectory.de/doku.php?id=pdclib:start)

* Creative Commons Zero license (public domain)
* Under active development, and not at full working release 1.0 yet
* Good for linking into kernels
* Support for about 120 functions, currently
* 10 (plus one optional) required syscalls need to be implemented
* No ASM -- should be fully portable

### [uClibc](https://www.uclibc.org/)

* LGPL license

### [Diet Libc](https://www.fefe.de/dietlibc/)

* GPL 2 license
* Optimized for small size
* Many features missing

### [Google's Bionic](https://android.googlesource.com/platform/bionic/)

* BSD license
* No support for locales
* No libthread\_db or libm implementation
* Its own smallish implementation of pthreads based on Linux futexes
* Support for x86, ARM and ARM thumb CPU instruction sets and kernel interfaces

### [Sortix Libc](https://sortix.org/source/sortix/tree/master/libc)

* ISC license.
* Implements large parts of the C and POSIX standards.
* Subset can be built as the kernel standard library libk.
* Supports over [70 pieces of third party software](https://gitlab.com/sortix/sortix/wikis/Ports).
* The source code is well organized and fairly straightforward.
* Static linking only at this time.
* Part of [Sortix](https://sortix.org) and assumes the Sortix system call ABI, which makes it cleaner.
* Some modification is required to support other system call ABIs depending on how similar the ABI is.

### [Libc11](http://libc11.org/)

* Public domain
* Written for the new C11 standards.
* Under development since November 2014. Currently still severely lacking in functionality.

### [mlibc](https://github.com/managarm/mlibc)

* MIT license
* Supports C11, POSIX and various linux and glibc extensions
* Highly modular (can turn off extensions if not wanted)
* Extremely easy to port to your OS
* Supports a large variety of ports (bash, gcc, wayland, xorg and many more)
* Supports dynamic and static linking

### [PDPCLIB](http://pdos.org)

* Public domain
* Under active development
* C90 only, no extensions whatsoever
* 16-bit, 32-bit and 64-bit
* Supports Win32 (x86 and ARM), Win64 (x64) MSDOS, AmigaOS, OS/2, Linux (x86, x64, ARM32, ARM64), MacOS, MVS, CMS, VSE, PDOS/386, z/PDOS, PDOS-generic, UEFI
* Other platforms can probably be added easily, including new platforms
* Not to be confused with PDCLIB (predates and inspired PDCLIB)

## Standards

Especially if you want to roll your own C lib, you may want to buy the ISO/IEC 9899 specification to work from.
It is not free. Expect a PDF to cost somewhere around $250 (US) or 250 Swiss Francs, depending on currency conversions.

On the other hand, the INCITS republishes these standards for a lot less: INCITS/ISO/IEC 9899-2011 can be purchased for about $60 (US) from the ANSI web store or from TechStreet.

The older standards (C89/C90, C99) are not commercially available anymore. To find the current standard, go to one of the
following sites and search for document "ISO/IEC 9899".

By the way, you can use latest draft of standard, it's publicly available for free and exactly the same as approved version. This is a path chosen by most open-source software, especially GCC and GLIBC relies on drafts published by ISO/IEC. Latest version of C2011 draft has the name ISO/IEC 9899 N1570 and can be downloaded [here (PDF)](http://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

### Specification Stores

* [From ANSI](http://webstore.ansi.org)
* [From SAI Global](http://infostore.saiglobal.com/store)
* [From ISO Store](http://www.iso.org/iso/home/store)

### Specifications

* [INCITS/ISO/IEC 9899-2011 at ANSI's eStandards Store](http://webstore.ansi.org/RecordDetail.aspx?sku=INCITS%2FISO%2FIEC+9899-2012)
* [INCITS/ISO/IEC 9899-2011 at Thomson Reuters TechStreet](http://www.techstreet.com/products/1852924)

## Literature

* [The Standard C Library by P.J. Plauger](https://www.amazon.com/dp/0131315099/)

Retrieved from "<https://wiki.osdev.org/index.php?title=C_Library&oldid=29895>"
