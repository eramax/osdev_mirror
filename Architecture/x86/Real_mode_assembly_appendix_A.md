---
title: "Real mode assembly appendix A"
date: "9 July 2023, at 05:05."
---

|  |
| --- |
| This page or section refers to its readers or editors using *I*, *my*, *we* or *us*. It should be [edited](https://wiki.osdev.org/index.php?title=Real_mode_assembly_appendix_A&action=edit) to be in an encyclopedic tone. |

*This is the appendix of the real mode assembly bare bones series, containing nifty tidbits of information, code, and ideas.*

## Contents

* [1 Links to other articles with code](Real_mode_assembly_appendix_A.md)
* [2 Code](Real_mode_assembly_appendix_A.md)
  + [2.1 Text in 640x480 16-colour graphics mode](Real_mode_assembly_appendix_A.md)
  + [2.2 80x60 text mode](Real_mode_assembly_appendix_A.md)

## Links to other articles with code

* [Printing to the screen without a db](../../Uncategorized/Printing_to_the_screen_without_a_db.md "Printing to the screen without a db")
* [Far Call Trick](https://wiki.osdev.org/index.php?title=Far_Call_Trick&action=edit&redlink=1 "Far Call Trick (page does not exist)")

## Code

### Text in 640x480 16-colour graphics mode

VGA video mode 12h is a 640x480 resolution, in which (with a little tweaking) can be used with your string printing function. All you have to do is add a mov bh,07h to allow regular coloured printing in graphics mode. At the moment, the cursor is disabled. You must find a way to eliminate it or do up a function specifically for printing in graphics mode.

### 80x60 text mode

As far as I can tell, there is no way to do this with standard VGA modes. If anyone has done this, please tell by emailing me at blasterman95 \_AT\_ gmail \_DOT\_ com or by PM'ing me on the forums! Thanks!

Retrieved from "<https://wiki.osdev.org/index.php?title=Real_mode_assembly_appendix_A&oldid=27912>"
