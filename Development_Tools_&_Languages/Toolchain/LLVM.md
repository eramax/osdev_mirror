---
title: "LLVM"
date: "6 September 2021, at 12:43."
---

LLVM is a compiler infrastructure for several languages. It consists of clang as the C compiler, the LLVM library (includes [llvm-mc](http://blog.llvm.org/2010/04/intro-to-llvm-mc-project.html) as the assembler) and lld as the linker. The LLVM library can be used to create several languages like Rust.

## OS Development with LLVM

LLVM recently has been used in development of BSDs.

One good thing about LLVM is that it is cross-compiler by design.

The following command gives the supported architectures

```
llc -version
```

As it is a cross compiler by default, clang can called to compile i686-elf for the simply by

```
clang -target i686-elf
```

To link the object files, simply use `ld.lld`, as for LLD, architectures doesn't matter.

### Building LLVM

:   *Main article:* [LLVM Cross-Compiler](LLVM_Cross-Compiler.md "LLVM Cross-Compiler")

Retrieved from "<https://wiki.osdev.org/index.php?title=LLVM&oldid=26382>"
