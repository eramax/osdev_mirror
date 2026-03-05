---
title: "Eleanore Semaphore"
date: "22 June 2020, at 13:53."
---

Eleanore Semaphore works in a darky corner of a small room with listings all around. Her system has evolved greatly since last year, though all she can show you is still the same: bunches of A and B displayed in no-obvious-order on a text console and that she controls with magic key combos. Hear her talking about how she implemented components programming, auto-dependencies resolving and virtual clock algorithm for her scheduler. Maybe you prefer a [different style](../../Development_Tools_&_Languages/Toolchain/What_order_should_I_make_things_in.md "What order should I make things in").

## Contents

* [1 The foundation of a kernel](#the-foundation-of-a-kernel)
  + [1.1 Threads, and maybe processes](#threads-and-maybe-processes)
  + [1.2 Synchronization](#synchronization)
  + [1.3 Userspace](#userspace)
    - [1.3.1 Virtual memory management](#virtual-memory-management)
    - [1.3.2 How can my processes talk to each other?](#how-can-my-processes-talk-to-each-other)
* [2 Eleanore's Bookshelf](#eleanores-bookshelf)
* [3 Eleanore Semaphore's opponents position](#eleanore-semaphores-opponents-position)
* [4 People and OSes related to Eleanore Semaphore](#people-and-oses-related-to-eleanore-semaphore)

## The foundation of a kernel

Ok, so you know what a [semaphore](Semaphore.md "Semaphore") is? Or maybe [monitors](https://wiki.osdev.org/index.php?title=Monitor&action=edit&redlink=1 "Monitor (page does not exist)") or just plain [message passing](Message_Passing.md "Message Passing") would be a better way to synchronize? 'Cos I guess we want to synchronize our processes. You want to write a [µ-kernel](../OS_Design/Microkernel.md "Microkernel") don't you, even if you actually wanted to run some tasks in the kernel for performance later?

Honestly, if you are like Eleanore, you probably have a pretty good idea of what you want the "big picture" to feel like, but little idea of how to get there. In fact, you'll probably be reading research papers pretty soon, so maybe the real answer hasn't been invented yet? And whether you are going to write just a barebones microkernel with the most simple possible [IPC](Message_Passing.md "Message Passing") system, or a sophisticated distributed [RPC](../../Uncategorized/RPC.md "RPC") model with [garbage collected](../../Uncategorized/Garbage_Collection.md "Garbage Collection") components, you are going to need some basics first.

And we are going to dive straight into the theory, but I guess that won't scare you, right?

### Threads, and maybe processes

We are going to be multi-threading, right? So we need [threads](../Processes_&_Threads/Thread.md "Thread"). Personally I'd start from the basic threads, because lots of ofter stuff depends on them. You don't need to actually do any multi-threading in your kernel, but that might be the easiest thing. In any case, you probably want some kind of [scheduler](../Processes_&_Threads/Scheduler.md "Scheduler") in your kernel. At least enough that you can tell a blocked thread from a ready-to-run thread.

Whether you really want processes at this point depends. The simple thing to do is to make them just some dummy object at this point, and flesh them out when [virtual memory management](../Memory_Management/Memory_Management.md "Memory Management") is implemented.

### Synchronization

You will then need some kind of syncronization primitives; probably at least some kind of semaphores. And while you can definitely get [mutual exclusion](../../Uncategorized/Mutual_Exclusion.md "Mutual Exclusion") with nothing but [spinlocks](../../Uncategorized/Spinlock.md "Spinlock"), you need a scheduler so that you can make your threads blocked, so you don't need to busy-loop.

And once we have synchronization in place, we are ready to start printing As and Bs in a predictable order, right?

### Userspace

Since a µ-kernel is nothing without userspace processes, you probably want to go into userspace relatively early. You could simulate them in kernel of course, and you can load them using GRUB or whatever you load your kernel with. But for real userspace you need two things. And you could do them in any order really.

And really, if you are like me, then you probably agree that these two are what makes an operating system different.

#### Virtual memory management

You probably need a manager for virtual memory and this is a good moment to design one. You have several options, like always:

* write a normal VMM in kernel
* write only the minimum in kernel, and support either:
  + separate pagers in userspace, or
  + self-paging

If you are going to support some kinds of userspace management (and even if you don't), you should probably consider how your IPC and VMM will interact before you start writing any high-level management code. But then again, most existing systems seem to be quite happy with a "regular" VMM.

Existing virtual memory management schemes that you might find useful include those in Unix, including [Linux](https://www.google.com/search?ie=utf-8&oe=utf-8&q=linux%20memory%20management), FreeBSD and others, VMS, [Windows NT](http://msdn.microsoft.com/library/en-us/dngenlib/html/msdn_ntvmm.asp) (and [VMS and NT similarities](http://www.winntmag.com/Windows/Articles/ArticleID/4494/pg/1/1.html)), [Mach](http://citeseer.ist.psu.edu/rashid87machineindependent.html) (and [Darwin](http://developer.apple.com/documentation/Darwin/Conceptual/KernelProgramming/Mach/chapter_6_section_5.html)), [L4](http://os.inf.tu-dresden.de/L4/doc.html), [Nemesis](http://www.cl.cam.ac.uk/Research/SRG/netos/old-projects/pegasus/publications/osdi99/paper.html) ([PDF](http://www.usenix.org/publications/library/proceedings/osdi99/full_papers/hand/hand.pdf)).

ToDo: should this stuff go to a separate "Virtual Memory" page?

#### How can my processes talk to each other?

For any future processes to be able to talk to each other (and eventually outside world) one needs some facilities for communication. What kind of you are going to have, depends on what exactly do you want your system to feel like, but you definitely want something. Some of the alternatives available are

* Unix style: [pipes](Unix_Pipes.md "Unix Pipes"), [sockets](../../Uncategorized/Socket.md "Socket"), [files](https://wiki.osdev.org/index.php?title=File&action=edit&redlink=1 "File (page does not exist)"), [select](../../Uncategorized/Select.md "Select")
* [Message Passing](Message_Passing.md "Message Passing"), or maybe [Remote Procedure Calls](../../Uncategorized/RPC.md "RPC")
* [Shared Memory](Shared_Memory.md "Shared Memory")
* maybe something totally new?

There are almost endless number of different possibilities and several variations of each.

## Eleanore's Bookshelf

Well, most of these aren't books, actually. More likely the proceedings of USENIX or Hot Topics in Operating Systems, stacks of printed articles from various universities ... She also has most of Andy's writings and will brew him a cup of fresh coffee when Linus comes back for the debates.

## Eleanore Semaphore's opponents position

A sophisticated IPC model and component objects are great, but what good are they if one can't communicate with the outside world? And what good is a sophisticated scheduler if all it can do is affect the order some As and Bs are printed on screen? And how can distributed systems be useful, if there is no working network? It's good to research things, but do you guys ever produce anything practical?

## People and OSes related to Eleanore Semaphore

* Brendan (BCOS)?
* Love4Boobies (Simplexity)
* *"do I qualify, I wrote the original article" -- [Mystran](https://wiki.osdev.org/index.php?title=User:Mystran&action=edit&redlink=1 "User:Mystran (page does not exist)") 12:57, 1 April 2007 (CDT)*
* gravaera
* ethereal (Sydi)
* *insert your names here*

Retrieved from "<https://wiki.osdev.org/index.php?title=Eleanore_Semaphore&oldid=24892>"
