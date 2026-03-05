---
title: "File:Flat list.png"
date: "12 April 2007, at 18:09."
---

* [File](Flat_list.png.md)
* [File history](Flat_list.png.md)
* [File usage](Flat_list.png.md)

[![File:Flat list.png](../assets/images/Flat_list.png)](../images/a/a4/Flat_list.png)

No higher resolution available.

[Flat\_list.png](../assets/images/Flat_list.png "Flat list.png") ‎(300 × 325 pixels, file size: 31 KB, MIME type: image/png)

based off of this diagram:

```
                                   address space
                        _______      ______
  Start--------------->|       |    |  (A) |
  Size--------------\  | free  | -> | free |
  Block_before       \ | space |    |------|
,-Block_after         \|_______|    |\\\\\\|
|                                   |\used\|
|                       _______     |\\\\\\|
| Start--------------->|       |    |------|
| Size--------------\  | free  |    |   (B)|
'-Block_before       \ | space | -> | free |
,-Block_after         \|_______|    |      |
|                                   |------|
|                       _______     |\used\|
| Start--------------->|       |    |---(C)|
| Size--------------\  | free  | -> | free |
'-Block_before       \ | space |    |------|
,-Block_after         \|_______|    |\\\\\\|
|                                   |\used\|
|                       _______     |\\\\\\|
| Start--------------->|       |    |------|
| Size--------------\  | free  |    |   (D)|
'-Block_before       \ | space | -> | free |
  Block_after         \|_______|    |______|
```

## File history

Click on a date/time to view the file as it appeared at that time.

|  | Date/Time | Thumbnail | Dimensions | User | Comment |
| --- | --- | --- | --- | --- | --- |
| current | [18:09, 12 April 2007](../assets/images/Flat_list.png) | [Thumbnail for version as of 18:09, 12 April 2007](../assets/images/Flat_list.png) | 300 × 325 (31 KB) | [Jhawthorn](https://wiki.osdev.org/User:Jhawthorn "User:Jhawthorn") ([talk](https://wiki.osdev.org/User_talk:Jhawthorn "User talk:Jhawthorn") | [contribs](https://wiki.osdev.org/Special:Contributions/Jhawthorn "Special:Contributions/Jhawthorn")) | based off of this diagram: <pre> address space \_\_\_\_\_\_\_ \_\_\_\_\_\_ Start--------------->| | | (A) | Size--------------\ | free | -> | free | Block\_before \ | space | |- |

You cannot overwrite this file.

## File usage

The following page uses this file:

* [Page Frame Allocation](../OS_Development_&_Theory/Memory_Management/Page_Frame_Allocation.md "Page Frame Allocation")

Retrieved from "<https://wiki.osdev.org/index.php?title=File:Flat_list.png&oldid=3669>"
