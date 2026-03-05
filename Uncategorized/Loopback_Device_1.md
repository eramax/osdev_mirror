---
title: "Talk:Loopback Device"
date: "3 July 2013, at 14:19."
---

This article talks about creating, mounting, and formating images under Linux and \*BSD. Being an OSDev wiki, however, I believe there should be theory behind loopback devices, discussion over the problems they cause (such as how in a microkernel a file operation on a loopback device may be cause a message to be sent through shell->vfs server->loopback server->vfs server->fat server), and how to implement a loopback device in an operating system.
--[MessiahAndrw](https://wiki.osdev.org/User:MessiahAndrw "User:MessiahAndrw") 00:24, 15 December 2006 (CST)

Be my guest - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 05:32, 15 December 2006 (CST)

## Copy Stage files

```
cp /lib/grub/i386-pc/stage[12] /mnt/myfloppy/grub
```

This folder no longer exists in modern distributions.

--[Funyotros](https://wiki.osdev.org/index.php?title=User:Funyotros&action=edit&redlink=1 "User:Funyotros (page does not exist)") 14:23, 27 May 2013 (CDT)

## Article Name

The documentation that I've read is always careful to point out that a "loop device" is a different thing than a "loopback device" -- and that what this article is talking about is a loop device, not a loopback device. Should we fix this? [Bewing](https://wiki.osdev.org/index.php?title=User:Bewing&action=edit&redlink=1 "User:Bewing (page does not exist)") 22:25, 28 June 2013 (CDT)

Absolutely! possibly with a redirect from Loopback Device? --[Aj](https://wiki.osdev.org/User:Aj "User:Aj") 09:18, 3 July 2013 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Loopback_Device&oldid=14896>"
