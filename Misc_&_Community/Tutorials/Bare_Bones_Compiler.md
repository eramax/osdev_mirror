---
title: "CompilerDev/Bare Bones Compiler"
date: "10 July 2023, at 17:58."
---

|  |  |
| --- | --- |
| [This page is under construction!](../../assets/images/Under_Construction.png "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

| Difficulty level |
| --- |
| ![Difficulty 2.png](../../assets/images/Difficulty_2.png) Medium |

[Compilers](../../Uncategorized/Compiler.md "Compiler") are a very important piece of software in any Operating System Developer's toolkit. Without it, your code would only be code. You would have to write all executables by hand, or in assembly, and then assemble it. Compilers make this easy by allowing us to use a higher level language, such as [C](../../Development_Tools_&_Languages/Languages/C_2.md "C"), [C++](../../Development_Tools_&_Languages/Languages/C++_1.md "C++"), or [D](../../Uncategorized/D_1.md "D"), in traditionally lower level programming. For example, Operating System development (such as the first builds of unix and apple DOS) used to have to be written in Assembly, which isn't neccesarily very portable, but with the creation of languages such as C, you are able to program in higher level, human-readable code that can be ported to any operating system that has a c compiler for it. Today, we are going to learn how to write a dsl in the C programming language.

**Disclaimer:** I am no where near an expert on the matter. This is not for people looking for advanced compiler lessons. This is for people who don't know anything about writing a compiler. Also, the code shown here might not necessarily be the best written, but the theories are tight.

## Required Knowledge:

* Knowledge of the C programming language and its standard library
* Basic Algorithim Design
* Ability to read a theory and implement it in code (if you have trouble with this, try practicing on a few [algorithms of varying difficulty](https://goo.gl/Bo4C5m))
* Knowledge of the [ELF](../../Development_Tools_&_Languages/Formats/ELF_1.md "ELF") file structure
* Knowledge of the Unix Operating System

## What This Tutorial Covers

## What This Tutorial Doesn't Cover

Retrieved from "<https://wiki.osdev.org/index.php?title=CompilerDev/Bare_Bones_Compiler&oldid=28201>"
