---
title: "Alta Lang"
date: "8 July 2020, at 14:56."
---

Why would anyone want to write something as complex as an operating system in something as clunky and old as C? Alta wants something different for her system, a new language for a more elegant operating system. She spends at least as much time on language design as on system design, in the hopes that if she can design the language to be clean enough and powerful enough, the system will simply fall into place. Or maybe you want to start with [something else](../Development_Tools_&_Languages/Toolchain/What_order_should_I_make_things_in.md "What order should I make things in").

## Contents

* [1 Elegant Notation for Elegant Design](#elegant-notation-for-elegant-design)
  + [1.1 Alta's Bookshelf](#altas-bookshelf)
  + [1.2 Alta's Critics](#altas-critics)
  + [1.3 People and OSes related to Alta Lang](#people-and-oses-related-to-alta-lang)

## Elegant Notation for Elegant Design

There is no question that C is  [not the only choice](Languages.md "Languages") for operating system programming. Many kernels have been written in assembly language, and languages as diverse as PL/1, [Ada](../Development_Tools_&_Languages/Languages/Ada.md "Ada"), Common Lisp, Forth, and Smalltalk have all been used successfully for OS projects. While it takes a great deal of work, implementing in a different language can pay dividends in the long run when you are designing the underlying abstractions of your system - or so the idea goes, at any rate.

To design a new language for the purpose of operating systems design is in some ways the logical extension of this, especially if you intend to tightly couple the language and the environment. Both Smalltalk-80 and most Forth systems were designed in this manner, and while they are not major players today, they were significant in their time, and still influence the way people program now. If you intend a really radical design, it is only natural to think that having an equally radical language to implement it in makes sense.

### Alta's Bookshelf

In addition to books on OS theory such as *[Modern Operating Systems](https://www.amazon.com/Modern-Operating-Systems-2nd-GOAL/dp/0130313580)* by Tanenbaum, much of Alta's shelf space is dedicated to books on compiler theory and language design, such as the Dragon book (*[Compilers: Principles, Techniques, and Tools](https://en.wikipedia.org/wiki/Compilers:_Principles,_Techniques,_and_Tools)* by Aho, Lam, Sethi and Ullman) and *[Advanced Programming Language Design](https://www.amazon.com/Advanced-Programming-Language-Design-Raphael/dp/0805311912)* by Finkel. There will also be books on the intricacies of her preferred programming paradigm(s), such as *Type Theory and Functional Programming*, *Object-Oriented Programming: A Unified Foundation*, or *The Art of the Meta-Object Protocol*.

### Alta's Critics

Designing and implementing a compiler suitable for systems work is nearly as difficult as designing an operating system. Designing a new language is, if anything, even more difficult. By taking on all three tasks at once, you are creating an insurmountable hurdle. Furthermore, you'll be cutting off most of the help others could give you, both in design and debugging, leaving you working without a net - where most OS developers spend their time hunting bugs in their OS, you'll be trying to determine if the bug is in the OS, in the language translator, or a result of some flaw in the language itself.

### People and OSes related to Alta Lang

* Kether by [Schol-R-LEA](https://wiki.osdev.org/User:Schol-r-lea "User:Schol-r-lea") (to be written in [Assiah](https://github.com/Schol-R-LEA/Assiah) and [Thelema](http://www.thelema-language.org))
* [Bjarke Walling](https://wiki.osdev.org/User:Walling "User:Walling")
* PHPOS by [thePowersGang](https://wiki.osdev.org/User:Thepowersgang "User:Thepowersgang")
* Lyric by [Ferrarius](https://wiki.osdev.org/User:Ferrarius "User:Ferrarius")
* [cicada](https://github.com/the-little-language-designer/cicada) by [xyh](https://wiki.osdev.org/User:Xyh "User:Xyh")
* [no92](https://wiki.osdev.org/User:No92 "User:No92")
* [kjam](https://wiki.osdev.org/User:Kjam "User:Kjam")
* Lisp is just too tempting! --[Alyssa](https://wiki.osdev.org/User:Alyssa "User:Alyssa")
* BCOS by [Brendan Trotter](https://wiki.osdev.org/index.php?title=User:Brendan&action=edit&redlink=1 "User:Brendan (page does not exist)"), though it also overlaps with [Eleanore Semaphore](../OS_Development_&_Theory/IPC/Eleanore_Semaphore.md "Eleanore Semaphore")
* [Josh Wyant](https://wiki.osdev.org/User:Joshw "User:Joshw")
* [eekee](https://wiki.osdev.org/User:Eekee "User:Eekee") intended to implement Forth for [Kaph](https://wiki.osdev.org/User:Eekee#Kaph "User:Eekee"), but has recently become interested in [Plain English Programming.](https://osmosianplainenglishprogramming.blog/)
* [PeterX](https://wiki.osdev.org/User:PeterX "User:PeterX") only half (one half liking Scheme and perhaps Python, the other half using Assembler and C)
* [Andrey Kapustin](https://wiki.osdev.org/User:Andreykapustin "User:Andreykapustin")
* Oberon (which is both an operating system and a programming language)
* *insert your names here*

Retrieved from "<https://wiki.osdev.org/index.php?title=Alta_Lang&oldid=24993>"
