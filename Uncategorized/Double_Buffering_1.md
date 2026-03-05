---
title: "Talk:Double Buffering"
date: "4 January 2024, at 21:52."
---

Double buffering is not difficult. The theory isn't difficult, the code isn't difficult, and it's amazingly easy to use. I fail to see why this has three blocks.
[JackScott](https://wiki.osdev.org/User:Jackscott "User:Jackscott") 23:25, 10 April 2009 (UTC)

:   I originally put that rating on it not really because of the difficulty, but more because of the fact that it's not something programmers would implement when they're only just starting out. Anyhow, you can change the difficulty rating to whatever you like, I just put it there because it had to have something. -- [Creature](https://wiki.osdev.org/User:Creature "User:Creature") 11:39, 11 April 2009 (UTC + 1)

A thing in the next to last paragraph in the page, the stuff about 'Invalidated rectangles' got me thinking a little... Isn't that practically the same as keeping track of the maximum and minimum pixel coordinates (x,y) you have modified? Which in turn would mean that you have the coordinates for the rectangle which needs to be updated, and don't have to repaint the rest of the screen? Sounds like something that many might find useful and which wouldn't be too hard to code, so my question is, shall I sit down and write a C code snippet for it? Or maybe someone already has an appropriate snippet?
--[Teodor väänänen](https://wiki.osdev.org/index.php?title=User:Teodor_v%C3%A4%C3%A4n%C3%A4nen&action=edit&redlink=1 "User:Teodor väänänen (page does not exist)") 16:47, 12 July 2009 (UTC)

## C/C++ examples

Is there really a need for two almost identical pieces of code just to show off reinterpret\_cast and the new-operator? If you're writing an OS in C++, you should be familiar with these two anyway.
--[Darkinsanity](https://wiki.osdev.org/index.php?title=User:Darkinsanity&action=edit&redlink=1 "User:Darkinsanity (page does not exist)") 19:17, 8 November 2014 (CST)

:   Besides being redundant, it also makes the glaring error of using bits per pixel instead of bytes per pixel. I'll clean it up - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 04:37, 9 November 2014 (CST)

## Requesting an example for reading/modifying video memory using double buffering

The text mentions double buffering can be used for text scrolling, as an example. I am having trouble understanding how. If the front buffer is in video memory (slow) and the back buffer is in main memory (fast), and you need to read what is currently being displayed, how is that done without reading from video memory?

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Double_Buffering&oldid=28547>"
