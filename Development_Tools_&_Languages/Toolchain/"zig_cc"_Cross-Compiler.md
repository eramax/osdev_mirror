---
title: "\"zig cc\" Cross-Compiler"
date: "3 May 2020, at 04:46."
---

If you want to write an operating system in C, you'll [need a cross-compiler](../../Uncategorized/Why_do_I_need_a_Cross_Compiler.md "Why do I need a Cross Compiler"). However, [building a GCC cross-compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler") can be painful. If you just want to write C (not C++), you can use [`zig cc`](https://andrewkelley.me/post/zig-cc-powerful-drop-in-replacement-gcc-clang.html) - a C cross-compiler that comes with the [Zig programming language](https://ziglang.org/). There are [pre-compiled binaries](https://ziglang.org/download/) for Windows, Linux, MacOS, and FreeBSD.

## Bare-Bones with `zig cc`

This section describes how to build [Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones") using `zig cc`. First off, install the following software:

* [Zig](https://ziglang.org/download/) (tested with version 0.6.0)
* GNU binutils (we just care about the [linker](LD.md "LD") - if `ld --version` reports "GNU ld", you're good to go)
* [NASM](../../Uncategorized/NASM.md "NASM")

Start off with the standard [Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones") setup, but use the `boot.asm` file provided in [Bare Bones with NASM](../../Misc_&_Community/Tutorials/Bare_Bones_with_NASM.md "Bare Bones with NASM") instructions (since Zig does not come with an assembler, just a C compiler). At that point, you can continue with [Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones"), but instead of using `i686-elf-gcc`, use the following command to build `kernel.c`:

```
zig build-obj --c-source kernel.c -target i386-freestanding
```

This should create a `kernel.o` file, just the same as if you had used gcc.

When you get to the linking step, we won't be able to use `i686-elf-gcc`, but luckily, modern versions of [GNU `ld`](LD.md "LD") are able to emulate almost any other linker, so we can use the system `ld` like so:

```
ld -m elf_i386 -T linker.ld -o myos.bin boot.o kernel.o
```

And at that point, you can carry on with [Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones"), and you should have an operating system, compiled without having to compile your own cross-compiler!

Retrieved from "<https://wiki.osdev.org/index.php?title=%22zig_cc%22_Cross-Compiler&oldid=24649>"
