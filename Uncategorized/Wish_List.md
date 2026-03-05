---
title: "Wish List"
date: "7 June 2024, at 13:38."
---

Below you will find a list of items that we 'need' on the OSDev wiki. They are divided in specific categories. Feel free to add a new item to the list if you would like more information on a specific topic.

If you want to help the wiki out or have some spare time, feel free to log in and add information about any of the requested topics or help maintain the wiki.

## Contents

* [1 Urgent (High Priority)](#urgent-high-priority)
* [2 Less Urgent (Normal Priority)](#less-urgent-normal-priority)
* [3 Not Very Urgent (Low Priority)](#not-very-urgent-low-priority)
* [4 Other](#other)

## Urgent (High Priority)

* [Memory management](../OS_Development_&_Theory/Memory_Management/Page_Frame_Allocation.md "Page Frame Allocation"): Review Solaris slab allocator, overview of the NetBSD UVM.

* Program Loading/Running (e.g. [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF"))

:   * Link versus load addresses.

* Newer Hardware

:   * STARTUP IPI driver interface dedicated page

* [Device Driver Interfaces](Device_Driver_Interfaces.md "Device Driver Interfaces")

:   * How does one make or implement one?
    * Loadable/Unloadable drivers.
    * How is DMA, bus, ... access done using a consistent driver interface?
      + Partially implemented in [Uniform Driver Interface](Uniform_Driver_Interface.md "Uniform Driver Interface")

* The Database of Knowledge

:   * Scan the forums for (huge) posts from Brendan/(Com)buster/Solar/... and somehow transfer their knowledge to the wiki.

## Less Urgent (Normal Priority)

* [Printing](Printing.md "Printing")

:   * [Printer Command Language](Printer_Command_Language.md "Printer Command Language")

* [File Systems](../OS_Development_&_Theory/Filesystems/File_Systems.md "File Systems")

:   * Information regarding missing file systems (see the above link: ext3, ext4, UDF, exFAT, ...).
    * How to implement a journaling file system.
    * [Virtual File Systems](../OS_Development_&_Theory/Filesystems/VFS.md "VFS"): Information about directory caches.

* [AML](../Booting_&_Firmware/ACPI/AML.md "AML")

:   * An AML reference
    * More information on AML

    :   * How to parse
        * Where found
        * How to use

## Not Very Urgent (Low Priority)

* [Microkernel](../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel")

:   * How to create a complete microkernel from scratch (IPC, process management, but not necessarily drivers).

* [Virtio](Virtio.md "Virtio")

:   * Benefits of using virtio (and let the host take care of the rest)
    * Subsystems (nic, block, console, 9P etc.)
    * PCI discover (Vendor id: 0x1AF, Device id: 0x103F)
    * Device initialization
    * Setting up virtio in QEMU/KVM/other

## Other

* [Stubs](Stubs.md "Category:Stubs"): Pages that exist, but are in need of expansion or merely have placeholder information.
* [In Progress](In_Progress_2.md "Category:In Progress"): Pages that might need some help getting finished.
* [Wanted Pages](https://wiki.osdev.org/Special:WantedPages "Special:WantedPages"): Pages that are referenced within other wiki pages but don't exist.
* [Wanted categories](https://wiki.osdev.org/Special:WantedCategories "Special:WantedCategories"): Categories that are referenced within other wiki pages but don't exist.
* [Unused categories](https://wiki.osdev.org/Special:UnusedCategories "Special:UnusedCategories"): Categories that are completely empty.
* [Orphaned pages](https://wiki.osdev.org/Special:LonelyPages "Special:LonelyPages"): Pages that are not yet referenced by any other wiki page (they are on the wiki, but no other page links to them).

:   If you created a new page you can add it to the relevant expanded [Main page templates](../Misc_&_Community/Meta/Main_Page_Templates.md "Category:Main Page Templates"), or even to the categorized main page if it concerns an important or wide range of topics.

* [Uncategorized pages](https://wiki.osdev.org/Special:UncategorizedPages "Special:UncategorizedPages"): Pages that are in need of one or more [categories](https://wiki.osdev.org/Special:Categories "Special:Categories").
* [Uncategorized categories](https://wiki.osdev.org/Special:UncategorizedCategories "Special:UncategorizedCategories"): Categories that aren't placed in any parent category (optimally, the only category without a 'parent' category should be the root category).
* [Broken Redirects](https://wiki.osdev.org/Special:BrokenRedirects "Special:BrokenRedirects"): Pages that redirect to non-existent pages.
* [Dead ends](https://wiki.osdev.org/Special:DeadendPages "Special:DeadendPages"): Pages that lack links to other articles.

Retrieved from "<https://wiki.osdev.org/index.php?title=Wish_List&oldid=29087>"
