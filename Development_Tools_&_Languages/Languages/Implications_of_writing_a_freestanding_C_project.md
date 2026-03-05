---
title: "Implications of writing a freestanding C project"
date: "6 March 2025, at 11:59."
---

When building an operating system or other freestanding project (that is, a project which for whatever reason cannot link to any of the [standard C libraries](C_Library.md "C Library")), you need to remember not to use any of those library functions in the project. Any code that requires functions for which the standard C library is normally used - including all the common stream I/O functions - must be provided as part of the project, or as system-specific library or system calls.

In the case of an operating system, porting the standard libraries is usually a priority, but this leads to a slightly different situation where the compiler on the development host must know to link the correct version of the library for the target system. The usual solution to this is to set up a separate [cross compiler](../Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") for compiling the OS code when the system is not self-hosting. Furthermore, this means that the new system must provide primitive system calls that those libraries can in turn use; the OS itself cannot use the standard library at all, and it is recommended that the OS-specific functions have different names from the standard ones to avoid confusion. This is true for any compiler targeting a different platform or OS, not just GCC; GCC is simply the most common case in OS dev.

## Contents

* [1 Freestanding Headers](Implications_of_writing_a_freestanding_C_project.md)
  + [1.1 Headers available as of C89](Implications_of_writing_a_freestanding_C_project.md)
  + [1.2 Headers available as of C99](Implications_of_writing_a_freestanding_C_project.md)
  + [1.3 Headers available as of C11](Implications_of_writing_a_freestanding_C_project.md)
  + [1.4 Headers available as of C23](Implications_of_writing_a_freestanding_C_project.md)

## Freestanding Headers

The C standard defines freestanding headers. They usually come along with your compiler and can be used in freestanding mode. These headers define data structures, data types, and macros without adding any function prototypes or references to standard functions.

### Headers available as of C89

[<float.h>](https://en.wikipedia.org/wiki/Float.h)  
[<limits.h>](https://en.wikipedia.org/wiki/Limits.h)  
[<iso646.h>](https://en.wikipedia.org/wiki/Iso646.h)  
[<stdarg.h>](https://en.wikipedia.org/wiki/Stdarg.h)  
[<stddef.h>](https://en.wikipedia.org/wiki/Stddef.h)

### Headers available as of C99

[<stdbool.h>](https://en.wikipedia.org/wiki/Stdbool.h)  
[<stdint.h>](https://en.wikipedia.org/wiki/Stdint.h)

### Headers available as of C11

<stdalign.h>  
<stdnoreturn.h>

### Headers available as of C23

<stdckdint.h>  
<stdbit.h>

Retrieved from "<https://wiki.osdev.org/index.php?title=Implications_of_writing_a_freestanding_C_project&oldid=29429>"
