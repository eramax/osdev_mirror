---
title: "Where Can I Find Information About Ports"
date: "12 August 2021, at 23:52."
---

|  |
| --- |
| This article's **tone or style** may not reflect the encyclopedic tone used throughout the wiki. See [Wikipedia's article on tone](https://en.wikipedia.org/wiki/Wikipedia:Writing_better_articles#Tone) for suggestions. |

|  |
| --- |
| This page or section refers to its readers or editors using *I*, *my*, *we* or *us*. It should be [edited](https://wiki.osdev.org/index.php?title=Where_Can_I_Find_Information_About_Ports&action=edit) to be in an encyclopedic tone. |

## Contents

* [1 Question: Where Can I Find Information About Ports?](Where_Can_I_Find_Information_About_Ports.md)
  + [1.1 Legacy Hardware And Backwards Compatibility](Where_Can_I_Find_Information_About_Ports.md)
  + [1.2 Legacy Software Interfaces](Where_Can_I_Find_Information_About_Ports.md)
  + [1.3 Standard Interfaces](Where_Can_I_Find_Information_About_Ports.md)
  + [1.4 Supporting Devices Is Difficult](Where_Can_I_Find_Information_About_Ports.md)
  + [1.5 Keep It Minimal](Where_Can_I_Find_Information_About_Ports.md)
* [2 Question: Shutdown, Graphics, Network, and Others](Where_Can_I_Find_Information_About_Ports.md)
  + [2.1 Shutdown (APM or ACPI)](Where_Can_I_Find_Information_About_Ports.md)
  + [2.2 Video (BIOS, VESA/VBE, VGA Interface, or Native)](Where_Can_I_Find_Information_About_Ports.md)
  + [2.3 Network Cards](Where_Can_I_Find_Information_About_Ports.md)
  + [2.4 Source](Where_Can_I_Find_Information_About_Ports.md)

## Question: Where Can I Find Information About Ports?

:   I have been trying to code a kernel (starting from Brandon's tutorial at osdever). I was lucky to find the ports to display data on screen, to read from a sector, to read the time ([CMOS](../../Hardware_&_Drivers/Other_Hardware/CMOS.md "CMOS")) and to reboot. Where can I find more information? I want to get into graphics mode, so that I can display images.

:   The long version: So, I started with a [tutorial](../../Misc_&_Community/Tutorials/Tutorials.md "Tutorials"), writing hello world was easy. Earlier I had worked on [assembly](../Languages/Assembly.md "Assembly") and wrote a simple text-drawing program using [BIOS](../../Booting_&_Firmware/Firmware/BIOS.md "BIOS") [interrupts](../../OS_Development_&_Theory/Interrupts/Interrupts.md "Interrupts"). But, this time I faced the [kernel](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels") stuff, and it used [ports](https://wiki.osdev.org/index.php?title=Ports&action=edit&redlink=1 "Ports (page does not exist)") to display data ("Hello World"). I have yet to read the [documents](https://wiki.osdev.org/index.php?title=Documentation&action=edit&redlink=1 "Documentation (page does not exist)") properly to appreciate everything. But, anyways I went on searching and I was able to replace "Hello World" with some data on the disk, which required the knowledge of [LBA](../../Uncategorized/LBA.md "LBA"). I had stumbled on cylinders etc ... the earlier way of reading sector which did not work for me. After knowing the [LBA](../../Uncategorized/LBA.md "LBA") ports, and going through [Ext2](../../OS_Development_&_Theory/Filesystems/Ext2.md "Ext2") [Documentation](https://wiki.osdev.org/index.php?title=Documentation&action=edit&redlink=1 "Documentation (page does not exist)"), I was able to read a small file on the disk. Later, going through other people's code, I came across the code to access [CMOS](../../Hardware_&_Drivers/Other_Hardware/CMOS.md "CMOS") time and how to reboot.

:   But, now when I want to add [shutdown](../../Uncategorized/Shutdown.md "Shutdown"), [graphics](../../Hardware_&_Drivers/Video/How_do_I_set_a_graphics_mode.md "How do I set a graphics mode") mode, [network](../../Hardware_&_Drivers/Network/Networking.md "Networking") and other things, its getting a little painful. I feel the need of a guide.

:   Kindly help!
:   Thank You.

Hi,

In *general*, all I/O ports are either part of a legacy/[ISA](../../Hardware_&_Drivers/Bus/ISA.md "ISA") device ([serial ports](../../Hardware_&_Drivers/Other_Hardware/Serial_ports.md "Serial ports"), [parallel ports](../../Hardware_&_Drivers/Other_Hardware/Parallel_port.md "Parallel port"), [PS/2 keyboard](../../Hardware_&_Drivers/Input/PS2_Keyboard.md "PS2 Keyboard"), [floppy](../../Hardware_&_Drivers/Storage/Floppy_Disk_Controller.md "Floppy Disk Controller"), [CMOS](../../Hardware_&_Drivers/Other_Hardware/CMOS.md "CMOS")) and/or part of the chipset, or part of a [PCI](../../Hardware_&_Drivers/Bus/PCI.md "PCI") device. Regardless of what it is you need the documentation for the specific thing (for e.g. for "XYZ ethernet card" you'd need the documentation for "XYZ ethernet card", and the documentation for "ABC ethernet card" will be useless).

##### Legacy Hardware And Backwards Compatibility

In some cases there's a legacy hardware interface for backward compatibility - for e.g. most video cards support the old [VGA](../../Hardware_&_Drivers/Video/VGA.md "VGA") I/O ports (until you put them into "native mode" so you can actually use most of it's features). These legacy interfaces are probably worth supporting until you've got proper device drivers. In this case you need the documentation for the legacy device (rather than the documentation for the correct/actual device). For e.g. for a "top of the line" ATI video card you'd want IBM's original [VGA](../../Hardware_&_Drivers/Video/VGA.md "VGA") documentation (or equivalent information).

##### Legacy Software Interfaces

Also, for some devices there's a legacy software interface. This is mostly limited to video cards though (the [VESA/VBE](../../Hardware_&_Drivers/Video/VGA_Resources.md "VGA Resources") interface) because the rest is too crappy[*how?*] (no sane person uses the BIOS for [serial ports](../../Hardware_&_Drivers/Other_Hardware/Serial_ports.md "Serial ports"), [parallel ports](../../Hardware_&_Drivers/Other_Hardware/Parallel_port.md "Parallel port"), [PS/2 keyboard](../../Hardware_&_Drivers/Input/PS2_Keyboard.md "PS2 Keyboard"), [floppy](../../Hardware_&_Drivers/Storage/Floppy_Disk_Controller.md "Floppy Disk Controller"), or [hard drives](../../Hardware_&_Drivers/Storage/ATA_PIO_Mode.md "ATA PIO Mode")[*why?*] even though it's possible in theory). Like the "legacy hardware interface", this is mostly just a short-term solution (basic functionality with no extra features and poor performance[*how?*]).

##### Standard Interfaces

Lastly, for some device types there's a standard interface. This includes [USB](../../Hardware_&_Drivers/Bus/USB.md "USB") controllers (AFAIK there's only 4 different standards for this - [UHCI](../../Uncategorized/UHCI.md "UHCI"), [EHCI](../../Uncategorized/EHCI.md "EHCI"), [XHCI](../../Uncategorized/XHCI.md "XHCI") and [OHCI](../../Uncategorized/OHCI.md "OHCI")) and [IDE](../../Hardware_&_Drivers/Storage/IDE.md "IDE")/[ATAPI](../../Uncategorized/ATAPI.md "ATAPI") hard disk controllers (but not [SCSI](../../Hardware_&_Drivers/Storage/SCSI.md "SCSI") controllers), and not much else. These standard interfaces are actually good interface (not legacy interfaces).

##### Supporting Devices Is Difficult

Mostly, to support all devices properly (without using legacy interfaces) you need to read through thousands of pieces of documentation and write thousands of different device drivers (and no, there are not thousands of guides, one for each device, or any other "hand holding" - you need to find, read and understand the manufacturer's documentation).

##### Keep It Minimal

Fortunately (IMHO), for a good OS design you don't actually need to write many device drivers[*according to who?*] (a few common drivers to get things started perhaps). You only really need to design, implement and document suitable device driver interface/s, so that other programmers can easily write the device drivers later. For example, you might write one device driver for one [ethernet](https://wiki.osdev.org/index.php?title=Ethernet&action=edit&redlink=1 "Ethernet (page does not exist)") card, and (hopefully, one day) twenty more people might use your [documentation](https://wiki.osdev.org/index.php?title=Documentation&action=edit&redlink=1 "Documentation (page does not exist)") (and your first device driver, as a reference) to implement fifty more device [drivers](https://wiki.osdev.org/index.php?title=Drivers&action=edit&redlink=1 "Drivers (page does not exist)") for fifty more [ethernet](https://wiki.osdev.org/index.php?title=Ethernet&action=edit&redlink=1 "Ethernet (page does not exist)") cards.

Basically what I'm saying is that (IMHO) sane OS developers don't actually write an OS. Instead they write [Bootloaders](../../Booting_&_Firmware/Bootloaders/Bootloader.md "Bootloader"), [kernels](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels"), and [documentation](https://wiki.osdev.org/index.php?title=Documentation&action=edit&redlink=1 "Documentation (page does not exist)"). Only after the [kernel](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels") and [documentation](https://wiki.osdev.org/index.php?title=Documentation&action=edit&redlink=1 "Documentation (page does not exist)") are entirely complete do they worry about device [drivers](https://wiki.osdev.org/index.php?title=Drivers&action=edit&redlink=1 "Drivers (page does not exist)"), [file systems](../../OS_Development_&_Theory/Filesystems/File_Systems.md "File Systems"), [applications](https://wiki.osdev.org/index.php?title=Applications&action=edit&redlink=1 "Applications (page does not exist)"), etc (except for some common/special case stuff that they need to test the kernel and the kernel's interfaces).

## Question: Shutdown, Graphics, Network, and Others

:   But, now when I want to add shutdown, graphics mode, network and other things, its getting a little painful.

##### Shutdown (APM or ACPI)

For shutdown there's 2 different "legacy software interfaces" ([APM](../../Uncategorized/APM.md "APM") and [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI")). [APM](../../Uncategorized/APM.md "APM") is old but simple, while [ACPI](../../Booting_&_Firmware/ACPI/ACPI.md "ACPI") is new but a huge over-complicated pain in the neck. To do it without these legacy software interfaces you'd need to see the documentation for each motherboard/chipset.

##### Video (BIOS, VESA/VBE, VGA Interface, or Native)

For video there's 2 legacy software interfaces (the original [BIOS](../../Booting_&_Firmware/Firmware/BIOS.md "BIOS") Int 0x10 interface, and the [VESA/VBE](../../Hardware_&_Drivers/Video/VGA_Resources.md "VGA Resources") extensions), plus one legacy hardware interface (the "[VGA standard](../../Hardware_&_Drivers/Video/VGA_Resources.md "VGA Resources")"). To do it properly you need programming information for each video card (which can be very difficult to obtain in some cases). Even if you do have good information a modern video a device driver is complex (especially if you start looking at 3D special effects and implementing a JIT compiler for shader language - e.g. similar features and performance to DirectX 10), and it could easily take over a year to implement a good device driver for one video card.

##### Network Cards

For [network cards](../../Hardware_&_Drivers/Other_Hardware/Network_Hardware.md "Category:Network Hardware") there is no legacy software interface and no legacy hardware interface - to do it properly you need the manufacturer's documentation (or equivalent documentation).

##### Source

The information contained here was roughly compiled from a post on the forums here, <http://forum.osdev.org/viewtopic.php?f=15&t=17704>.

Retrieved from "<https://wiki.osdev.org/index.php?title=Where_Can_I_Find_Information_About_Ports&oldid=26316>"
