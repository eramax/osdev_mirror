---
title: "Talk:Stack Smashing Protector"
date: "22 October 2014, at 23:28."
---

## Err...

I looked at the IBM page linked. It uses a random value for the *whole* guard, *or* the { 0, 0, '\n', 255 } sequence I changed the article to. No randomizing of only the 255. It doesn't explain anything about the "why", though, and if I see it correctly the page refers to a *patch* to GCC. We have no idea how GCC implements it internally in the current version. Some more information as to the significance of the { 0, 0, '\n', 255 } sequence would be nice. -- [Solar](https://wiki.osdev.org/User:Solar "User:Solar") 13:42, 2 July 2010 (UTC)

:   [[1]](http://rocklinux.net/people/clifford/BufferOverflow/slide500.html): "If no random numbers are available, the four bytes { 0, 0, "\n", 255 } are used. Most read-functions terminate when reading one of this values. So it's not possible to overwrite the stackframe pointer or the return address." -- [Alfaomega08](https://wiki.osdev.org/index.php?title=User:Alfaomega08&action=edit&redlink=1 "User:Alfaomega08 (page does not exist)") 03:53, 10 June 2012 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Stack_Smashing_Protector&oldid=16950>"
