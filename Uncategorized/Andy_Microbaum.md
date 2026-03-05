---
title: "Andy Microbaum"
date: "18 August 2024, at 21:05."
---

Andy abhors monolithic kernels like Linux, Windows or BSD. He rather writes a carefully designed little kernel that does some basic stuff and leaves the rest for user space.

## Contents

* [1 Pro's & Con's](#pros-cons)
* [2 Going further than Andy Microbaum](#going-further-than-andy-microbaum)
* [3 Andy Microbaum's bookshelf](#andy-microbaums-bookshelf)
* [4 Andy Microbaum's opponents position](#andy-microbaums-opponents-position)
* [5 People and OSes related to Andy Microbaum](#people-and-oses-related-to-andy-microbaum)

## Pro's & Con's

Pro:

* easier to maintain

Con:

* more overhead
* harder to program

## Going further than Andy Microbaum

Consider other kernel designs: Layered, modular or even smaller (nanokernel, exokernel)

## Andy Microbaum's bookshelf

Research papers on microkernels

## Andy Microbaum's opponents position

Monolithic kernel (= all in one big kernel) [Mono Lizzy](Mono_Lizzy.md "Mono Lizzy")

See also the famous [Tanenbaum–Torvalds debate](https://en.wikipedia.org/wiki/Tanenbaum%E2%80%93Torvalds_debate)

## People and OSes related to Andy Microbaum

* Amoeba [[1]](https://www.cs.vu.nl/pub/amoeba/) (a libre distributed OS)
* Mach (the fundament of Hurd)
* QNX is a proprietary 32-bit POSIX OS. Its microkernel design was chosen to allow extreme modularity allowing it to run on extremely tiny hardware. Its GUI was also modular and designed similarly to a microkernel. In the 90s, a demo was made, fitting onto a single 1.4MB floppy disk the OS with window system, GUI web browser and other programs, web server, a virtual file device creating dynamic content for the web server, and network drivers.
* [PeterX](https://wiki.osdev.org/User:PeterX "User:PeterX") I'm strongly against a monolithic kernel, so I fall more or less under the microkernel category
* [eekee](https://wiki.osdev.org/User:Eekee "User:Eekee") -- I'm planning a microkernel with the goal of making it easy to write new services, even trivial ones. The relative ease of maintaining a microkernel also attracted me, and I'm enjoying the challenge of designing interfaces for minimal overhead.

Retrieved from "<https://wiki.osdev.org/index.php?title=Andy_Microbaum&oldid=29225>"
