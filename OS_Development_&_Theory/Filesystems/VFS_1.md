---
title: "Talk:VFS"
date: "31 May 2021, at 00:32."
---

### Reading / Writing

Section 3.2 states that the VFS should translate positions into sectors and whatnot, but that seems to be the job of the native filesystem driver, no? I thought the point of a VFS was to redirect file read/writes to the appropriate filesystem driver, and the filesystem driver does all the hard work of translating positions to sectors and whatnot. Am I wrong in this assumption? --[Rizxt](https://wiki.osdev.org/index.php?title=User:Rizxt&action=edit&redlink=1 "User:Rizxt (page does not exist)") 19:32, 30 May 2021 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:VFS&oldid=26027>"
