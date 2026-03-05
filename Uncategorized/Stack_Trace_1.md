---
title: "Talk:Stack Trace"
date: "1 March 2023, at 23:46."
---

Nice article. I think it should say something about the compiler need to output stack frames for all functions, else walking the stack will fail in some way. The assumption is that EBP (the stack frame pointer) is always saved on the stack for a call. An extended stack walking routine could take DWARF or other debugging information into account to determine the last stack frame. - [Walling](https://wiki.osdev.org/User:Walling "User:Walling") 19:25, 15 March 2009 (UTC)

I didn't find this code to work, so I've added an implementation in assembly which gets the right values for me. - [Synon](https://wiki.osdev.org/index.php?title=User:Synon&action=edit&redlink=1 "User:Synon (page does not exist)") 12:08, 7 January 2018 (CST)

The link at the bottom just leads to a 404 page. Is there a new source for it? - [Techflash](https://wiki.osdev.org/User:Techflash "User:Techflash") 16:45, 1 Mar 2023 (GMT-7)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Stack_Trace&oldid=27647>"
