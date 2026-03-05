---
title: "Talk:ATA read/write sectors"
date: "23 May 2011, at 17:54."
---

# Various issues

Several things that annoy me about this page:

* The code requires longmode
* The code does not check for error messages
* The code does not document the input properly - it can't be used as-is
* The code does not document several magic numbers, and it's hardwired for a specific drive.
* There already exists several ATA pages, including sample code. Why do we need a new one?

Merge with ATA? Discard the page altogether? Rewrite the code? - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 09:14, 23 May 2011 (UTC)

It's much worse. Apparently, we have a whole bunch of ATA articles:

* [IDE](../Hardware_&_Drivers/Storage/IDE_1.md "IDE")
* [ATAPI](ATAPI_1.md "ATAPI")
* [ATA read/write sectors](write_sectors_1.md "ATA read/write sectors")
* [ATA PIO Mode](../Hardware_&_Drivers/Storage/ATA_PIO_Mode_1.md "ATA PIO Mode")
* [ATA/ATAPI using DMA](../Hardware_&_Drivers/Other_Hardware/ATAPI_using_DMA_1.md "ATA/ATAPI using DMA")
* [ATA/ATAPI Power Management](ATAPI_Power_Management.md "ATA/ATAPI Power Management")
* [ATA in x86 RealMode (BIOS)](../Booting_&_Firmware/Firmware/ATA_in_x86_RealMode_(BIOS).md "ATA in x86 RealMode (BIOS)")

and reading/writing is covered in quite a few places, one way or another. There's a lot duplicated information so, except for the last article on the list, all of them should probably be merged. I doubt it'll be very easy though, it looks like a lot of work---I did the significantly easier job of merging two articles into [Detecting Memory (x86)](../OS_Development_&_Theory/Memory_Management/Detecting_Memory_(x86)_1.md "Detecting Memory (x86)") in the past and it still took me quite a while; maybe we should just delete all of them and start fresh (tounge in cheek).

The CPU operating mode-specific code is indeed another problem; C should be used instead. It's not the only article like this :( --[Love4boobies](https://wiki.osdev.org/User:Love4boobies "User:Love4boobies") 16:34, 23 May 2011 (UTC)

:   Regarding the whole lot: the entire ATA set is a huge volume of text, and for overview it's probably a good reason to keep the pages a separate. That said, IDE is a disputed and shares a lot with the [ATA PIO Mode](../Hardware_&_Drivers/Storage/ATA_PIO_Mode_1.md "ATA PIO Mode") page as well as having some information missing in the other. The problem is, both pages together have the full set of information, but IDE also has some stuff that's actually wrong. A merge has been proposed before on [Talk:IDE](../Hardware_&_Drivers/Storage/IDE_1.md "Talk:IDE"), and there's a [forum thread](http://forum.osdev.org/viewtopic.php?f=8&t=22508). Now it appears that we have to merge even more -\_-
:   - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 17:44, 23 May 2011 (UTC)
:   P.S. I pointed the ATA article to the category (instead of the broken page) and updated the indexing a bit in the fashion it was probably intended to be.

# Deletion

Although I created that article. I vote for a deletion.
[Nicola](https://wiki.osdev.org/index.php?title=User:Nicola&action=edit&redlink=1 "User:Nicola (page does not exist)")

I vote for a merge in the long run, provided there is new information here. --[Love4boobies](https://wiki.osdev.org/User:Love4boobies "User:Love4boobies") 17:12, 23 May 2011 (UTC)

There is hardly any *new* information here, which brings me to the question: why did you create it? Apparently the existing content was not sufficient for any reason? - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 17:44, 23 May 2011 (UTC)

Just wanted to make it as a 'fastfood' example for those guys successfully entered long mode. - [Nicola](https://wiki.osdev.org/index.php?title=User:Nicola&action=edit&redlink=1 "User:Nicola (page does not exist)")

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:ATA_read/write_sectors&oldid=11551>"
