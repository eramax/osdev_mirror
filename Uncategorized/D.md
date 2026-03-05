---
title: "D"
date: "3 October 2023, at 10:08."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=D&action=edit) to it. |  |

D is a programming language, originally created by Walter Bright (from Digital Mars). Originally, the idea was to fix up some parts of C++, but in the meantime, some parts have completely changed. Even though the syntax of the D programming language is similar to that of C++, it is not a variant.

The D language is a language suitable for OS development, as some people on the forums have already stated. It might, however, require some extra changes. There is also a tutorial available on [how to build a D cross compiler](../Development_Tools_&_Languages/Toolchain/GDC_Cross-Compiler.md "GDC Cross-Compiler") (using GDC).

## Limitations

D is designed to be a systems language and is perfectly capable of running directly on the hardware with nothing more than an stub in assembly to jump to your main function. However, a lot of the language's features besides the most basic are tightly integrated into the standard library. Attempting to do string operations, slice arrays, hash arrays, use smart pointers, type checking on types not known at compile time, and a myriad of other features will lead to a number of missing symbols at link time that aren't well documented at all. Attempting to use reference the [Phobos](http://www.digitalmars.com/d/2.0/phobos/phobos.html) source and port the required functions will soon make you realize how interdependent functions are one another and before you know it you've ported the majority of Phobos in to your kernel (which by the way, references the C standard library a lot).

So in reflection, unless you want to port a D standard library into your kernel from the beginning, the only advantage of D over C or C++ for kernel programming is the advance templating and conditional compile features.

Of course, you could think about writing a 'stub' kernel in D, and then linking it with existing C libraries, like the [OSKit](OSKit.md "OSKit").

## See Also

### External Links

* [How to build a D cross-compiler](../Development_Tools_&_Languages/Toolchain/GDC_Cross-Compiler.md "GDC Cross-Compiler")
* [D kernel bare bones](../Development_Tools_&_Languages/Languages/D_bare_bones.md "D bare bones")
* [OS in D language (forums)](http://forum.osdev.org/viewtopic.php?f=15&t=18914)

Retrieved from "<https://wiki.osdev.org/index.php?title=D&oldid=28361>"
