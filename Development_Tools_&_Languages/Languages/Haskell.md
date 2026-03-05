---
title: "Haskell"
date: "18 July 2016, at 23:39."
---

Haskell is a functional programming language that can be used for operating system development.

This page won't describe the pros and cons or the features of using Haskell for kernel development. You can find out more about Haskell on [Wikipedia](https://en.wikipedia.org/wiki/Haskell_(programming_language)). Just like with most other languages, you still require some [assembly](Assembly.md "Assembly") to jump into your Haskell code.

## Contents

* [1 Getting started](#getting-started)
* [2 Compilers](#compilers)
* [3 Operating Systems in Haskell](#operating-systems-in-haskell)
* [4 See Also](#see-also)

## Getting started

The most popular method though has been to use a small [C](C.md "C") or [assembly](Assembly.md "Assembly") [microkernel](../../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel"), and use Haskell to implement the servers.

Being a functional programming language, it may be hard to adapt a lot of example code written in imperative languages, therefore a heavy theoretical understanding of operating systems and the concepts involved is required. That being said, you're not completely alone; try Googling for "Haskell on Bare Bones", and more general terms such as "Functional Languages in Operating Systems".

## Compilers

The [Glasgow Haskell Compiler](http://haskell.org/ghc/) is the recommended compiler for Haskell. GHC can output executables (though perhaps not in all of the [Executable Formats](../Formats/Executable_Formats.md "Executable Formats") required), assembly, byte code, [Core](https://downloads.haskell.org/~ghc/7.8.1/docs/html/users_guide/an-external-representation-for-the-ghc-core-language-for-ghc-6.10.html), object files, LLVM (and possibly Clang depending, on the host OS) executables, [C--](http://www.cs.tufts.edu/~nr/c--/index.html), and finally ANSI C code (which you can send through your favorite C compiler, such as GCC). *Caveat emptor*: the C output from GHC is highly obfuscated, as it hard-codes stack and heap management, and essentially consists of many small, inter-connected procedures (spaghetti code).

## Operating Systems in Haskell

* [Kinetic](http://intoverflow.wordpress.com/kinetic/)
* [House](http://programatica.cs.pdx.edu/House/)

## See Also

* [HaskellWiki](http://www.haskell.org/)
* [C--](http://www.cs.tufts.edu/~nr/c--/index.html)
* [Calling Haskell from C](https://wiki.haskell.org/Calling_Haskell_from_C)
* [Calling C from Haskell](http://www.macs.hw.ac.uk/~dsg/gph/docs/4.06/users_guide/glasgow-ccalls.html)
* [GHC Backends](https://downloads.haskell.org/~ghc/7.8.3/docs/html/users_guide/code-generators.html)
* [The Haskell Foreign Function Interface](https://www.cse.unsw.edu.au/~chak/haskell/ffi/ffi.pdf)

Retrieved from "<https://wiki.osdev.org/index.php?title=Haskell&oldid=19494>"
