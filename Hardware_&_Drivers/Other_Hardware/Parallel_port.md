---
title: "Parallel port"
date: "20 September 2025, at 07:02."
---

The **IEEE 1284 parallel port** is an external 8-bit parallel computer bus common from the late 1970s to early 2000s for connecting printers, scanners, and external storage devices to home and office computers (functioning as a much cheaper, slower and worse alternative to [SCSI](../Storage/SCSI.md "SCSI")). The IEEE 1284 standard defines 5 operating modes for this interface, as well as 3 different connectors.

The parallel port is also referred to as the **Centronics port** (after the first manufacturer to implement the interface) or **Line Printer Terminal (LPT)** port.

## Contents

* [1 IEEE 1284 Connectors](#ieee-1284-connectors)
* [2 IEEE 1284 Operating Modes](#ieee-1284-operating-modes)
* [3 Registers & Common Address](#registers-common-address)
* [4 Parallel Port Software Interface](#parallel-port-software-interface)
  + [4.1 Data Register](#data-register)
  + [4.2 Status Register](#status-register)
  + [4.3 Control Register](#control-register)
* [5 Standard Parallel Port Mode](#standard-parallel-port-mode)
  + [5.1 Centronics Handshaking](#centronics-handshaking)
* [6 See Also](#see-also)
  + [6.1 Threads](#threads)

## IEEE 1284 Connectors

There are three different connectors:

* 25-pin DB-25 D-Sub Connector (Common on PC Side)
* 36-pin 'Centronics' Connector (Common on Printer Side)
* 36-pin Miniature Connector (Very Rare)

For the purposes of programming the parallel port, the connector used is irrelevant.

## IEEE 1284 Operating Modes

* **Standard Parallel Port (SPP)** - Also referred to as **Compatibility Mode** in IEEE 1284.
* **Nibble Mode**
* **Bi-Directional Mode**
* **Enhanced Parallel Port (EPP)**
* **Extended Capabilities Port (ECP)**

## Registers & Common Address

Common base addresses are:

* LPT1: 0x378 (or occasionally 0x3BC) (IRQ 7)
* LPT2: 0x278 (IRQ 6)
* LPT3: 0x3BC (IRQ 5)

The [BIOS Data Area](../../OS_Development_&_Theory/Memory_Management/Memory_Map_(x86).md "Memory Map (x86)") should contain the IO base addresses of any existing parallel ports

## Parallel Port Software Interface

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Parallel_port&action=edit) to it. |  |

|  |
| --- |
| **NOTE:** Before doing anything, make sure to set the parallel ports mode to Standard or Normal in the BIOS instead of ECP/EPP if anything fails from your programming efforts, preferably before exhausting your options |

Each parallel port has three IO port registers, Data, Status and Control. Their addresses are relative to the base address of the parallel port in question.

### Data Register

Address = Base Address + 0

Any byte writen to this register is put on pins 2 through 9 of the port.
Any read from this register reflects the state of the port.

### Status Register

Address = Base Address + 1

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bit 0 | Bit 1 | Bit 2 | Bit 3 | Bit 4 | Bit 5 | Bit 6 | Bit 7 |
| Reserved | Reserved | IRQ | ERROR | SELECT\_IN | PAPER\_OUT | ACK | BUSY |

The ERROR, ACK and BUSY signals are active low when reading from the IO port.

### Control Register

Address = Base Address + 2

|  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Bit 0 | Bit 1 | Bit 2 | Bit 3 | Bit 4 | Bit 5 | Bit 6 | Bit 7 |
| STROBE | AUTO\_LF | INITIALISE | SELECT | IRQACK | BIDI | Unused | Unused |

The INITIALISE signal is active low when writing to the IO port.

The STROBE signal is for handshaking and alerts the printer to data being ready at the data port.

AUTO\_LF is the Automatic Line-Feed signal. If this is set and the printer receives a Carriage-Return character (0x0D), the printer will automatically perform a Line-Feed (character 0x0A) as well.

INITIALISE, sometimes called PRIME, alerts the device that data that a data conversation is about to start. This signal may result in a printer performing a reset and any buffers being flushed.

## Standard Parallel Port Mode

This is the most basic of the parallel modes. The other modes are EPP and ECP. All systems should support this mode and it may well be the default at boot time. Some BIOSes also support setting the default mode of the parallel port. In this mode, the Data register and the Control register are Write-Only and the Status register is Read-Only.

In Standard (or Compatibility) mode, data is sent using a mechanism called Centronics Handshaking, described below.

This mode requires communuication handshaking to be performed by software which limits the maximum data throughput of the port. This means that a standard mode has a maximum transfer rate of around 1000 bytes per second, depending on the timings of the computer and receiving device. The more advanced types (or modes) of parallel ports, EPP and ECP, reduce this by providing hardware-based handshaking. Relieving software of this requirement reduces CPU load and increases the port's maximum potential speed.

For a line printer, this method should be enough to get things going, simply sending characters using this method to the parallel port while the printer is online should get the print head moving, assuming no buffers are in the way to store the values.

Depending on the connected device, you may have to raise the INITIALISE signal before data transmission to ready the device, and possibly again after in order to flush any buffers.

### Centronics Handshaking

In Standard (or Compatibility) mode, data is sent to the connected device by writing the byte to the data port, then pulsing the STROBE signal. This pulse informs the device that data is ready to be read. The device will respond by raising its BUSY signal and then reading the data and performing some processing on it. Once this processing is complete, the device will lower the Busy signal and may raise a brief ACK signal to indicate that it has finished.

```cpp
 // Sends a byte to the printer
 void Parallel_SendByte( unsigned char pData )
 {
 	unsigned char lControl;
 
 	// Wait for the printer to be receptive
 	while ( ! inb( 0x379 ) & 0x80 )
 	{
 		Timer_Delay( 10 );
 	}
 
 	// Now put the data onto the data lines
 	outb( 0x378, pData );
 
 	// Now pulse the strobe line to tell the printer to read the data
 	lControl = Ports_In8( 0x37A);
 	outb( 0x37A, lControl | 1 );
 	Timer_Delay( 10 );
 	outb( 0x37A, lControl );
 
 
 	// Now wait for the printer to finish processing
 	while ( ! inb( 0x379 ) & 0x80 )
 	{
 		Timer_Delay( 10 );
 	}
 }
```cpp
Timer\_Delay() pauses processing for the specified number of milliseconds. inb() and outb() read and write a byte of data to/from the IO port. You can find the IO functions in the [Inline Assembly Examples page](../../Uncategorized/Examples_1.md "Inline Assembly/Examples").

[**`lpthandler.tar:`** Code and binary for "LPT Handler for Windows"](http://devel.archefire.org/TextRecordings/lpthandler.tar)

[**YouTube video:** Basics of Parallel Port Programming Under Windows, Part 1 of 2](https://www.youtube.com/watch?v=sJRbGohmA3M)

[**YouTube video:** Basics of Parallel Port Programming Under Windows, Part 2 of 2](https://www.youtube.com/watch?v=zAxeCLuWZCk)

![![Win32 lpthandler exe 0000.jpg](../../assets/images/Win32_lpthandler_exe_0000.jpg)](File/Win32_lpthandler_exe_0000.jpg)

```cpp
/*
 In short we only need:

  outl(LPT_Base_Address+2, 0);          //Reset Control port with 0
  outl(LPT_Base_Address,   0xFF-0x00);  //Write Data Port with any byte value
*/

//Here the LPT_Base_Address can be:
//
//          0x3BC -- LPT1
//          0x378 -- LPT1
//          0x278 -- LPT2
//          0x3BC -- LPT3
///

//We need to reset the Control Port writing a 0
//to configure their options, controlled for each of
//their bits:
///
  outl(LPT_Base_Address+2, 0);

//Now send an value betwewen 0 and 255 to the data port:
///
  outl(LPT_Base_Address, 0xFF-0x00);
```

## See Also

### Threads

* [Easy Parallel Port Programming Tests (Under Windows)](http://forum.osdev.org/viewtopic.php?t=30279 "topic:30279")

Retrieved from "<https://wiki.osdev.org/index.php?title=Parallel_port&oldid=29671>"
