---
title: "Talk:Bochs VBE Extensions"
date: "15 October 2025, at 16:57."
---

Ok, since this topic keeps coming up on the forum, I decided to make a Wiki page for the subject. There's still a lot of TODOs, but mainly on how Bochs treats out of bound values, and some miscellaneous stuff that's probably not used that much. [Jal](https://wiki.osdev.org/index.php?title=User:Jal&action=edit&redlink=1 "User:Jal (page does not exist)") 05:44, 5 March 2008 (CST)

:   I made some additions with the knowledge I gained during my experiments with BGA in both Bochs and QEMU. I hope you like it. Actually in some cases they behave very differently even if they implement the same protocol. I'm still making some experiments, so at some point I might add more. --[Walling](https://wiki.osdev.org/User:Walling "User:Walling") 06:40, 26 October 2008 (UTC)

I tried to follow this document. It seems there might be a problem with the section [Using a linear frame buffer](Bochs_VBE_extensions.md "Bochs VBE extensions"). With version 2.4.1 of bochs, I do an Output Word on the Index IO Port with VBE\_DISPI\_INDEX\_ENABLE and then Output Word on the data port VBE\_DISPI\_ENABLED | VBE\_DISPI\_LFB\_ENABLED. In the document, it specifies that VBE\_DISPI\_INDEX\_ENABLE | VBE\_DISPI\_LFB\_ENABLED should be sent to the index and then VBE\_DISPI\_ENABLED on the data port. Can someone confirm this? --[Threesevenths](https://wiki.osdev.org/index.php?title=User:Threesevenths&action=edit&redlink=1 "User:Threesevenths (page does not exist)") 16:59, 6 August 2009 (UTC)

:   You are right, that was a stupid typo. It should read VBE\_DISP\_ENABLED instead of VBE\_DISPO\_INDEX\_ENABLE. Thanks for noticing it (you can see the code example does it right). [Jal](https://wiki.osdev.org/index.php?title=User:Jal&action=edit&redlink=1 "User:Jal (page does not exist)") 09:17, 21 October 2009 (UTC)

## Writing 0x20 to VGA\_ATT\_W

For a custom QEMU BIOS I found that it is necessary to write the value 0x20 to the VGA\_ATT\_W register (`0x3c0`, or the first register in the [VGA section of the MMIO region](https://www.qemu.org/docs/master/specs/standard-vga.html#mmio-area-spec)). I don't understand what it does however, as I just copied it from EDK2. Perhaps this article could clarify what it does and why it is necessary?

I've skimmed [VGA Hardware](../../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") but it does not seem to contain information about this particular value.

[Demindiro](https://wiki.osdev.org/User:Demindiro "User:Demindiro") ([talk](https://wiki.osdev.org/index.php?title=User_talk:Demindiro&action=edit&redlink=1 "User talk:Demindiro (page does not exist)")) 16:57, 15 October 2025 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Bochs_VBE_Extensions&oldid=29711>"
