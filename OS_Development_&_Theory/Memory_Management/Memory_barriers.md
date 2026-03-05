---
title: "Memory barriers"
date: "22 August 2018, at 04:05."
---

Memory barriers ensure ordering of load/store commands.

Usually CPUs and compilers reorder these instructions for more efficient execution. Lock-free algorithms often require that perceived execution order be strict, that's when memory barriers or memory fences come in handy.

More detailed description in following articles:

Memory Ordering in Modern Microprocesors, [Part 1](http://www.linuxjournal.com/article/8211) and [Part 2](http://www.linuxjournal.com/article/8212)

Ridiculous Fish's [controversial article](http://ridiculousfish.com/blog/posts/barrier.html) about using and abusing memory barriers. (and [some bashing of this article](http://www.thinkingparallel.com/2007/02/19/please-dont-rely-on-memory-barriers-for-synchronization/) just for a different POV)

[Documentation with explanations on what memory barriers are used in linux kernel and why.](http://www.gelato.unsw.edu.au/lxr/source/Documentation/memory-barriers.txt)

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Memory_barriers&action=edit) to it. |  |

Retrieved from "<https://wiki.osdev.org/index.php?title=Memory_barriers&oldid=22592>"
