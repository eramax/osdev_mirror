---
title: "Signals"
date: "10 January 2020, at 14:38."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Signals&action=edit) to it. |  |

Signals are a Unix invention for asynchronous signaling, and were integrated into the C standard (<signal.h>). When a process receives a signal (send by hardware, or another process using raise()), a *signal handler* is called. A signal handler is a C function that handles the signal; which function to call on which signal is defined by passing its function pointer to the signal() function. (If no signal handler is defined for a given signal, a raise() of that signal aborts the program.)

## Handling

Signal handling is *tricky*, since it breaks the single-control-flow structure of a C program. Not only that but in C, almost nothing is atomic, not even something like i++ (unless i is of type sig\_atomic\_t)---note that C11 adds more atomicity support. Make sure you read the manuals.

## See Also

* [The Linux Signals Handling Model](http://www.linuxjournal.com/article/3985)
* [Introduction to Unix Signals Programming](https://web.archive.org/web/20130926005901/http://users.actcom.co.il/~choo/lupg/tutorials/signals/signals-programming.html)
* [some discussion on IRC about interrupting syscalls with signals](https://freenode.logbot.info/osdev/20200110#c3058656)

Retrieved from "<https://wiki.osdev.org/index.php?title=Signals&oldid=24290>"
