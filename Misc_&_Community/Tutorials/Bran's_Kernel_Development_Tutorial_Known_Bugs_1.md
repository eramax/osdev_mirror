---
title: "Talk:Bran's Kernel Development Tutorial Known Bugs"
date: "18 June 2020, at 13:00."
---

I was going to change where the .rodata section is, but figured I'd ask for opinions first. Currently we're telling newbies to add the .rodata section to .text, but IMO that's a horrible place to put it. It should be put in the .data section (whether before or after .data doesn't matter), as static strings ARE data, and by placing them in .data they wouldn't be marked as executable and that's always a good thing. --[quok](https://wiki.osdev.org/User:Quok "User:Quok") 16:32, 27 August 2008 (UTC)

:   I agree and disagree: I agree it shouldn't go in .text, as I do not want to cause some bug in my code to start executing my static strings. .rodata is read-only, like .text, but it's not executable and should therefore be marked as such. Placing .rodata in .text predates the NX bit, since without it there's not much difference. But I disagree it should go in .data, since .data is writeable and .rodata should not be, by definition. Therefore I think .rodata should go in it's own section, \*and\* in its own segment so that the segment where the .text section is in can be marked read-only, execute, the segment of .rodata can be marked read-only, no execute, and the .data segment can be marked read-write, no execute. [Jal](https://wiki.osdev.org/index.php?title=User:Jal&action=edit&redlink=1 "User:Jal (page does not exist)") 10:44, 24 November 2009 (UTC)

## strange placements

I'm at lost why the linked script uses these strange AT placements, combined with a . = ALIGN(), instead of just an ALIGN() in place of the AT. So something like this (ignoring the .rodata problems above):

`SECTIONS
{`

```` ```asm
 .text phys : AT(phys)
 {
   code = .;
   *(.text)
   *(.rodata)
 }
 .data : ALIGN(4096)
 {
   data = .;
   *(.data)
 }
 .bss : ALIGN(4096)
 {
   bss = .;
   *(.bss)
 }
 end = ALIGN(4096);
``` ````

`}`

That makes it much more readable, imho. EDIT: does anyone now why it's formatted so weird?

[Jal](https://wiki.osdev.org/index.php?title=User:Jal&action=edit&redlink=1 "User:Jal (page does not exist)") 10:49, 24 November 2009 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Bran%27s_Kernel_Development_Tutorial_Known_Bugs&oldid=24788>"
