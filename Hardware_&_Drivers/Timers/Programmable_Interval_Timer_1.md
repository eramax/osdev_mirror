---
title: "Talk:Programmable Interval Timer"
date: "30 May 2012, at 09:54."
---

## QEMU Bugs?

I just removed the following interjection from the page:

```sql
The PIT isn't emulated properly on QEMU/VirtualBox. 
Use real machines or Bochs to test it (if you delay 
function works well on QEMU this doesn't mean it will 
work on a real machine). There is also a piece of bad 
PIT code in books, so look out!!!
```

This isn't helpful at all - it doesn't say what specific emulated behaviour is a trait of QEMU, what the code being used is, and what the related fix would have to be. If an issue, it might have better been filed as a bug at QEMU itself, or it might be a problem specific to the poster. In all, we already know that QEMU is lacking in many more corners than the typical differences in physical hardware, but the combination of the PIT and QEMU has never been mentioned on the forums so there's no reason at all to mention this here without knowing the details. - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 04:54, 30 May 2012 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Programmable_Interval_Timer&oldid=13472>"
