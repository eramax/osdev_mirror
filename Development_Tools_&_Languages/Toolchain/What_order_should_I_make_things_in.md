---
title: "What Order Should I Make Things In?"
date: "9 October 2024, at 17:06."
---

This is a question of style. You can start at the start and dig straight in, writing a bootsector, then a minimal kernel, and build from there. You could skip the bootsector, and use a ready-made bootloader like [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") (it's open for discussion whether [rolling your own bootloader](../../Booting_&_Firmware/Bootloaders/Rolling_Your_Own_Bootloader.md "Rolling Your Own Bootloader") is a valuable experience or a waste of time). You can also write bits and pieces in no specific order, and just put them together at the very end. There is probably no right or wrong way to go about doing it. If you would like an overview of things that are handy to get working (and are practically a must for every OS), you can keep on reading.

## Contents

* [1 For the starter](What_order_should_I_make_things_in.md)
* [2 Style Extremes](What_order_should_I_make_things_in.md)
  + [2.1 Lino Commando](What_order_should_I_make_things_in.md)
  + [2.2 Nick Stacky](What_order_should_I_make_things_in.md)
  + [2.3 James T. Klik](What_order_should_I_make_things_in.md)
  + [2.4 Eleanore Semaphore](What_order_should_I_make_things_in.md)
  + [2.5 Alta Lang](What_order_should_I_make_things_in.md)
  + [2.6 Stan Dard](What_order_should_I_make_things_in.md)
  + [2.7 Richard Theseus](What_order_should_I_make_things_in.md)
  + [2.8 Mister Perfect](What_order_should_I_make_things_in.md)
  + [2.9 Andy Microbaum](What_order_should_I_make_things_in.md)
  + [2.10 Dizz Tracked](What_order_should_I_make_things_in.md)
  + [2.11 Mono Lizzy](What_order_should_I_make_things_in.md)
  + [2.12 Ideas for new Archetypes](What_order_should_I_make_things_in.md)
  + [2.13 Archetypes to avoid](What_order_should_I_make_things_in.md)

## For the starter

1. Printing strings and integer numbers (both decimal and hex) on the screen is certainly a must. This is one of most basic ways of debugging, and virtually all of us have gone through a kprint() or kout in version 0.1.0.
2. Outputting to a serial port will save you a lot of debugging time. You don't have to fear losing information due to scrolling. You will be able to test your OS from a console, filter interesting debug messages, and automatize some tests.
3. Having a working and reliable interrupt/exception handling system that can dump the contents of the registers (and perhaps the address of the fault) will be very useful.
4. Plan your memory map (virtual, and physical) : decide where you want the data to be
5. The heap: allocating memory at runtime (**malloc** and **free**) is almost impossible to go without. It should be implemented as soon as possible.

Once those steps are completed, whether you'll try to have a working GUI before you have a filesystem, multitasking or module-loading is completely up to you. Try to sketch out what is likely to depend on what, and do things in 'least dependent first' order.

For instance, the GUI could depend on the filesystem to load bitmaps or resources, but you don't necessarily need bitmaps in your very first GUI. Good advice in such a case is to design the interface of the filesystem first (be it open/close/read/write or something else), and then go on with whatever you prefer, respecting the interface on both sides.

## Style Extremes

OSDev seems to have "archetypes" among the OSDevers (and the OS they develop). Of course, the idea that most people have of a "complete" kernel includes most (if not all) of the items listed below.

### Lino Commando

:   *Main article:* [Lino Commando](../../Uncategorized/Lino_Commando.md "Lino Commando")

He's been impressed by the "naked beauty" of DOS times. The first thing he wants to have is a blinking cursor after a ">" symbol so that he can type commands. No matter if there's no way to start two programs at the same time: he just needs a text editor and a filesystem driver.

### Nick Stacky

:   *Main article:* [Nick Stacky](../../Uncategorized/Nick_Stacky.md "Nick Stacky")

His test-machine has no keyboard and no screen (no one needs that). All he needs is NICs (Network Interface Cards)... plenty of NICs... and an Ethernet cable to see if his kernel responds to pings and routes packets correctly. His kernel has powerful multithreading and a complete TCP/IP stack, of course.

### James T. Klik

:   *Main article:* [James T. Klik](../../Uncategorized/James_T._Klik.md "James T. Klik")

Look through the window: see that background with alpha-blending and the anti-aliased fonts? See the corner of the screen? That's Klik's start menu! Hmm, no: I have no so-called 'programs' folder, as I can't load any applications for now, but here's a 16-items list of test cases for my WidgetToolKit.

### Eleanore Semaphore

:   *Main article:* [Eleanore Semaphore](../../OS_Development_&_Theory/IPC/Eleanore_Semaphore.md "Eleanore Semaphore")

Works in a dark corner of a small room with listings all around. Her system has much evolved since last year, though all she can show you is still the same: bunches of A's and B's displayed in no obvious order on a text console that she controls with magic key combinations. You hear her talking about how she implemented component programming, auto-dependency-resolving and a virtual clock algorithm for her scheduler.

### Alta Lang

:   *Main article:* [Alta Lang](../../Uncategorized/Alta_Lang.md "Alta Lang")

Why would anyone want to write something as complex as an operating system in something as clunky and old as C? Alta wants something different for her system: a new language for a more elegant operating system. She spends at least as much time on language design as on system design, in the hopes that if she can design the language to be clean enough and powerful enough, the system will simply fall into place.

### Stan Dard

:   *Main article:* [Stan Dard](../../Uncategorized/Stan_Dard.md "Stan Dard")

Stan knows how things should be. It's all nicely written down in standards. He sees how they fit together to form a beautiful system, well, if you disregard all the parts where the standard is stupid. He has a reasonably complete implementation of the areas he knows about and not-terribly-impressive code for the areas he is unskilled in.

### Richard Theseus

:   *Main article:* [Richard Theseus](../../Uncategorized/Richard_Theseus.md "Richard Theseus")

Richard likes his current OS very much, except for one thing: it's not written by him. Bit by bit, he wants to replace the parts of his current OS with his own code. His ultimate aim is to have an identical copy of his host OS, but with his code.

### Mister Perfect

:   *Main article:* [Mister Perfect](../../Uncategorized/Mister_Perfect.md "Mister Perfect")

Mister Perfect wants to write a perfect operating system, as he looks at all the flaws current operating systems have. He researches many design and implementation possibilities in order to decide what is better. He starts over multiple times in order to assure quality and perfectness.

### Andy Microbaum

:   *Main article:* [Andy Microbaum](../../Uncategorized/Andy_Microbaum.md "Andy Microbaum")

Andy is a fan of small kernels who put much stuff done in a monolithic kernel into userspace.

### Dizz Tracked

:   *Main article:* [Dizz Tracked](../../Uncategorized/Dizz_Tracked.md "Dizz Tracked")

Dizz gets distracted by unneccessary side projects.

### Mono Lizzy

:   *Main article:* [Mono Lizzy](../../Uncategorized/Mono_Lizzy.md "Mono Lizzy")

Lizzy likes to put everything into one big kernel.

### Ideas for new Archetypes

* **Edward Scissorhands** - Sounds like something designed on paper to do everything but completely broken in practice, I see architecture astronauts rather doing vaporware (e.g. you'd never get to see the Scissorhanded implementation the architecture would require)
* **Real Man** - Writes an entire operating system in Assembly, preferably in real mode. Abhors [Quiche Eaters](https://en.wikipedia.org/wiki/Real_Men_Don't_Eat_Quiche) and [Pascal](https://en.wikipedia.org/wiki/Real_Programmers_Don%27t_Use_Pascal).
* **Vizier Studio** - Visual Studio people.
* **Barry Pi** - ARM people.
* **Racing Carl** - Does all in protected mode Assembler and rewrites the latest 3D library and tries to squeeze the last bit of speed out of the code.

### Archetypes to avoid

* **[Cowboy Coder](../../Uncategorized/Cowboy_Coder.md "Cowboy Coder")** - Someone who eagerly jumps into coding without any plan.
* **[Dae Dreamer](../../Uncategorized/Dae_Dreamer.md "Dae Dreamer")**- Someone who spends all their time day dreaming and reading about operating systems, but hasn't yet started one.
* **[Duct von Tape](../../Uncategorized/Duct_von_Tape.md "Duct von Tape")** - Someone that reuses a lot of code and combines it into a horrible frankenstein of a project. Or perhaps [lovecraftian](../../Uncategorized/Lovecraftian.md "Category:Lovecraftian")?
* **[Sir Dunning-Kruger](../../Uncategorized/Sir_Dunning-Kruger.md "Sir Dunning-Kruger")** - Someone overestimating his/her skills dramatically.

Retrieved from "<https://wiki.osdev.org/index.php?title=What_Order_Should_I_Make_Things_In%3F&oldid=29273>"
