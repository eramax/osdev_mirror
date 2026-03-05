---
title: "Richard Theseus"
date: "25 September 2020, at 15:20."
---

Richard likes his current OS very much, except for one thing: it's not written by him. Bit by bit, he wants to replace the parts of his current OS with his own code. His ultimate aim is to have an identical copy of his host OS, but with his code. Maybe you prefer a [different approach](../Development_Tools_&_Languages/Toolchain/What_order_should_I_make_things_in.md "What order should I make things in")

## Contents

* [1 Pro's & Con's](#pros-cons)
* [2 Subtypes](#subtypes)
* [3 Going further than Richard](#going-further-than-richard)
* [4 Richard's bookshelf](#richards-bookshelf)
* [5 Richard Theseus's opponents position](#richard-theseuss-opponents-position)
* [6 People and OSes related to Richard Theseus](#people-and-oses-related-to-richard-theseus)

## Pro's & Con's

Since Richard already has a working OS, he can decide which parts of the system he wants to start working with. He could start with writing his own text editor and compiler and other userland binaries, or he could start with the kernel or device drivers. Testing the code is simple, since other parts of the OS are stable and in known working condition.

Once Richard has his new kernel ready, there are many userland programs already available.

Richard can't change the inner workings of his OS much, since it has to be compatible with the host OS. Even if he would notice bad design decisions in his host OS (which he won't, since the host is perfect), there's little he could do about it.

## Subtypes

* DOS cloner

The DOS cloner loves real mode, BIOS interrupts and Assembler

* Windows cloner

The Windows cloner loves a GUI and the general Look and Feel and ease of use of Windows

* Unix cloner

The Unix cloner loves standards (for example POSIX, ANSI etc.), the "Everything is a file" philosophy, the shell and its tools and the X Window System. (Note that some people liking the Unix way still make innovations, so they are not simple cloners.)

## Going further than Richard

Deviating from the host OS standards and creating something original.

## Richard's bookshelf

Richard has to know the inner workings of his host OS extremely well.

## Richard Theseus's opponents position

Is an OS made by copying the functionality of another OS actually a new OS at all? Greek philosophers have pondered the same questions back when family of Richard was sailing on the [ship sailed by the mythic Greek hero Theseus](https://en.wikipedia.org/wiki/Ship_of_Theseus).

## People and OSes related to Richard Theseus

* GNU and xv6 (both cloning Unix)
* ReactOS (cloning Windows)
* FreeDOS (cloning MS-DOS)
* Haiku (cloning BeOS)

Retrieved from "<https://wiki.osdev.org/index.php?title=Richard_Theseus&oldid=25201>"
