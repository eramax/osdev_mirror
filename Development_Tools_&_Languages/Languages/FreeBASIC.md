---
title: "FreeBASIC"
date: "12 December 2011, at 14:47."
---

FreeBASIC is the name of a modern Basic language variant, as well as the corresponding compiler. Whereas classic Basic can not do native OS development, Freebasic comes with lots of features useful for OS Development.

## Contents

* [1 Overview](FreeBASIC.md)
* [2 Usage](FreeBASIC.md)
* [3 Runtime Library](FreeBASIC.md)
* [4 See Also](FreeBASIC.md)
  + [4.1 Articles](FreeBASIC.md)
  + [4.2 External Links](FreeBASIC.md)

## Overview

Apart from being mostly QuickBasic compatible, it offers the following useful features:

* Unsigned data types
* Inline assembly
* Pointers
* Callbacks
* A portable runtime.

The major downside is that most of the BASIC-specific instructions require the runtime which can not be easily used in an freestanding environment. The consequence is that several typical BASIC constructs can not be used until runtime support is included, making development very tricky.

## Usage

FreeBASIC has a command line syntax similar to that of [GCC](../Toolchain/GCC.md "GCC"):

```
fbc -c -o kernel.o kernel.bas
```

to link the output:

```
ld -T script.ld -o kernel.bin kernel.o
```

To get a running start, there is a [FreeBasic Bare Bones](../../Misc_&_Community/Tutorials/FreeBasic_Bare_Bones.md "FreeBasic Bare Bones") tutorial that ends in a working "hello world" kernel.

## Runtime Library

In an freestanding environment, the runtime is unavailable. Programmers should take care not to use any of the following:

* Strings
* Dynamic arrays (only local, fixed-size arrays are allowed)
* Globals of any kind. All information must be passed in arguments.
* All non-primitive built-in functions, i.e. anything more complex than + - \* / and the logic operators.
* IO functions, including port outs and ins, peek and poke.

You'll need to provide a runtime init to allow the use of globals, you'll need a malloc() to get strings and arrays working (the rest of the dependencies are cross-platform ctype+stdlib functions and don't pose much of a problem).

If you sit down and think about it, writing a kernel in C, and writing the same thing in FreeBASIC is just about the same. Of course, there's that huge language difference, what with FreeBASIC's syntax resembling English a little more than C...but to do anything useful, both strategies need a C runtime and library. With the FB kernel, after you've managed to port a C library, you could think about porting the FB runtime on top. What's more, FB can link into existing C libraries, so porting a C library isn't a pain.

## See Also

### Articles

* [FreeBasic Bare Bones](../../Misc_&_Community/Tutorials/FreeBasic_Bare_Bones.md "FreeBasic Bare Bones") tutorial
* Alternative [Languages](../../Uncategorized/Languages.md "Languages") in general.

### External Links

* FreeBasic [homepage](http://www.freebasic.net/)
* The [FreeBasic Manual](http://www.freebasic.net/wiki/wikka.php?wakka=DocToc)
* FreeBASIC tutorial: [syntax highlighting in gedit](http://www.ascii-world.com/fb-to-gedit-howto)

Retrieved from "<https://wiki.osdev.org/index.php?title=FreeBASIC&oldid=12296>"
