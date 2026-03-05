---
title: "I/O Ports"
date: "12 December 2025, at 20:06."
---

An **I/O port** is usually used as a technical term for a specific address on the x86's IO bus. This bus provides communication with devices in a fixed order and size, and was used as an alternative to memory access. On many other architectures, there is no predefined bus for such communication and all communication with hardware is done via memory-mapped IO. This also increasingly happens on modern x86 hardware.

## Contents

* [1 Looking for a list of ports](Can_I_have_a_list_of_IO_Ports.md)
* [2 Port abuse](Can_I_have_a_list_of_IO_Ports.md)
* [3 The list](Can_I_have_a_list_of_IO_Ports.md)
* [4 See Also](Can_I_have_a_list_of_IO_Ports.md)
  + [4.1 Articles](Can_I_have_a_list_of_IO_Ports.md)
  + [4.2 External Links](Can_I_have_a_list_of_IO_Ports.md)

## Looking for a list of ports

As an operating system developer, **you should not be looking for this**. "Standardized" I/O ports are only used in some situations, such as hardware that was present on pre-PCI (AT and compatible, etc.) PC hardware. Examples of devices using "standardized" I/O ports are the [floppy drive](../Hardware_&_Drivers/Storage/Floppy_Disk_Controller.md "Floppy Disk Controller"), [serial](../Hardware_&_Drivers/Other_Hardware/Serial_Ports.md "Serial Ports") and [parallel](../Hardware_&_Drivers/Other_Hardware/Parallel_port.md "Parallel port") ports, However, most ports are claimed by plugin cards[*which?*] you might not have and some[*which?*] are even assigned via PNP which means that any port could be used for the device in question. If you want access to a device, you will need to look up the details for the device in question, and if some fixed port is involved, it will tell you. It is not technically feasible to have a complete mapping of ports to devices as you won't get access to it.

## Port abuse

The original IBM PC decoded only the bottom 10 address bits for I/O ports, both on the motherboard and on IBM's expansion cards. That means that there are up to 64 port addresses mapping to the same port on the same device. Similarly, later devices (by IBM and others) chose to avoid conflict with the original PC devices by using a sparse register file. The bottom bits would be defined as constant, and the *top bits* would instead be used for the index. You would get ports number 0x82E8, 0x86E8, 0x8AE8 and so on. Such ISA devices are typically prone to interfering with [PCI](../Hardware_&_Drivers/Bus/PCI.md "PCI") assigned IO addresses due to their spread.

Modern implementations of old devices (typically IDE and VGA controllers) have an implementation that is mentioned to be plug-and-play with moving registers, but they are still able to listen to legacy ports and respond accordingly.

## The list

If you have found a port number and you are still wondering what it's meant to do, here's a list of the most common ports:

| Port range | Summary |
| --- | --- |
| 0x0000-0x001F | The first legacy [DMA controller](../Hardware_&_Drivers/Bus/ISA_DMA.md "ISA DMA"), often used for transfers to floppies. |
| 0x0020-0x0021 | The first [Programmable Interrupt Controller](../OS_Development_&_Theory/Interrupts/PIC.md "PIC") |
| 0x0022-0x0023 | Access to the Model-Specific Registers of Cyrix processors. |
| 0x0040-0x0047 | The [PIT](../Hardware_&_Drivers/Timers/PIT.md "PIT") (Programmable Interval Timer) |
| 0x0060-0x0064 | The ["8042" PS/2 Controller](2_Controller_3.md "\"8042\" PS/2 Controller") or its predecessors, dealing with keyboards and mice. |
| 0x0070-0x0071 | The [CMOS](../Hardware_&_Drivers/Other_Hardware/CMOS.md "CMOS") and [RTC](../Hardware_&_Drivers/Timers/RTC.md "RTC") registers |
| 0x0080-0x008F | The [DMA](../Hardware_&_Drivers/Other_Hardware/DMA.md "DMA") (Page registers) |
| 0x0092 | The location of the fast [A20](../Architecture/x86/A20.md "A20") gate register |
| 0x00A0-0x00A1 | The second [PIC](../OS_Development_&_Theory/Interrupts/PIC.md "PIC") |
| 0x00C0-0x00DF | The second [DMA](../Hardware_&_Drivers/Other_Hardware/DMA.md "DMA") controller, often used for soundblasters |
| 0x00E9 | Home of the [Port E9 Hack](../Development_Tools_&_Languages/Debugging/Bochs.md "Bochs"). Used on some emulators to directly send text to the hosts' console. |
| 0x0170-0x0177 | The secondary [ATA](https://wiki.osdev.org/ATA "ATA") harddisk controller. |
| 0x01F0-0x01F7 | The primary [ATA](https://wiki.osdev.org/ATA "ATA") harddisk controller. |
| 0x0278-0x027A | Parallel port |
| 0x02F8-0x02FF | Second [serial port](../Hardware_&_Drivers/Other_Hardware/Serial_Ports.md "Serial Ports") |
| 0x03B0-0x03DF | The range used for the [IBM VGA](../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware"), its direct predecessors, as well as any modern video card in legacy mode. |
| 0x03F0-0x03F7 | [Floppy disk controller](../Hardware_&_Drivers/Storage/FDC.md "FDC") |
| 0x03F8-0x03FF | First [serial port](../Hardware_&_Drivers/Other_Hardware/Serial_Ports.md "Serial Ports") |
| 0x0CF8 | Register CONFIG\_ADDRESS of [PCI](../Hardware_&_Drivers/Bus/PCI.md "PCI") Configuration Space Mechanism #1 |
| 0x0CFC | Register CONFIG\_ADDRESS of [PCI](../Hardware_&_Drivers/Bus/PCI.md "PCI") Configuration Space Mechanism #1 |

## See Also

### Articles

* [Port IO](Port_IO.md "Port IO")

### External Links

* [Bochs' map of I/O ports to functions](http://bochs.sourceforge.net/techspec/PORTS.LST)

Retrieved from "<https://wiki.osdev.org/index.php?title=I/O_Ports&oldid=29787>"
