---
title: "Talk:GDT Tutorial"
date: "12 November 2025, at 07:29."
---

### Bit shifting error in second code sample

```` ```cpp
 // Create the high 32 bit segment
 descriptor  =  limit       & 0x000F0000;
 descriptor |= (flag <<  8) & 0x00F0FF00;
 descriptor |= (base >> 16) & 0xFF0000FF;
``` ````

At the last line, the upper 8 bits will always be 0. What is the proper shifting?

:   Thanks. Fixed on the page. [John](https://wiki.osdev.org/User:Jnc100 "User:Jnc100") 14:07, 13 June 2012 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:GDT_Tutorial&oldid=29756>"
