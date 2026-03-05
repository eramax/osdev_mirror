---
title: "Extensible Driver Interface"
date: "9 July 2023, at 16:27."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Extensible_Driver_Interface&action=edit) to it. |  |

The Extensible Driver Interface (EDI) is a driver interface that is intended to be portable between OSes while standardizing as little functionality as possible.

## Contents

* [1 Introduction](Extensible_Driver_Interface.md)
* [2 See Also](Extensible_Driver_Interface.md)
  + [2.1 External Links](Extensible_Driver_Interface.md)
  + [2.2 Threads](Extensible_Driver_Interface.md)

## Introduction

In 2006, Eli Gottlieb made EDI after deciding that [UDI](UDI.md "UDI") standardized too much. It is designed to be small, extensible, and require very little from the system providing the implementation. This is done by using an object oriented model accessed using C functions, allowing drivers and operating systems in almost all languages to use it.

## See Also

### External Links

* [EDI Specification and sample driver](https://sourceforge.net/projects/glider-kernel/files/EDI%20Headers%20and%20Docs/)
* [OSNews article written by the creator of EDI](https://www.osnews.com/story/16602/Introducing_the_Extensible_Driver_Interface)

### Threads

* [Project announcement](http://forum.osdev.org/viewtopic.php?t=637 "topic:637")
* [Discussion thread](http://forum.osdev.org/viewtopic.php?t=16592 "topic:16592")

Retrieved from "<https://wiki.osdev.org/index.php?title=Extensible_Driver_Interface&oldid=27966>"
