---
title: "Sparc Hardware Docs"
date: "18 June 2024, at 14:53."
---

## Contents

* [1 Leon Sparc Documentation](#leon-sparc-documentation)
* [2 Historical Documentation for Sun Sparc Hardware](#historical-documentation-for-sun-sparc-hardware)
* [3 I/O Programming](#io-programming)
* [4 Note/TODO](#notetodo)

## Leon Sparc Documentation

* [Leon Sparc Downloads](https://www.gaisler.com/index.php/downloads)

## Historical Documentation for Sun Sparc Hardware

* [FOSS Open Hardware Documentation](http://wikis.sun.com/display/FOSSdocs/Home)
* [Manual for Force CPU-8VT describes a sun4m like machine](http://www.innovative-research.com/manuals/CPU-8VT_TechnicalGuide.pdf)
* [Good Manuals for the Sparcbook 3gx a SparcStation 5 clone (grab 3gx.pdf)](http://www.sunhelp.org/tadpole/SPARCBook/)

## I/O Programming

All early SparcStations used the Z8530 serial chip as well as the Ultra 1. Ultra 5 and 10 use the SAB82532.

As qemu emulates mostly early SparcStations at this point it may be best to start there.

Serial chips specific documentation

* [Scanned Zilog 8530 Technical Manual (15Mb pdf)](http://bitsavers.org/pdf/zilog/_dataBooks/00-2057-03_Z8030_Z-BUS_SCC_Z8530_SCC_Serial_Communications_Controller_Technical_Manual_Sep1986.pdf)
* [Newer Z8530 PDF ~1.3MB](http://www.eit.lth.se/fileadmin/eit/courses/edi021/datablad/Periphery/Communication/z8530.pdf)

Note that on SparcStations, the Z8530 is controlled through a an Sbus to Ebus bridge via the slave I/O controller and is not programmed directly refer to the system manuals. EBus is a slow 8 bit peripheral bus.

The Slavio chip controls serial, nvram, TOD clock etc.

* [Slave IO Documentation](http://www.linux-mips.org/pub/linux/mips/doc/NCR/NCR89C105.txt)

The Macio chip controls Onboard Ethernet, SCSI , and

* [Macio Documentatino](http://www.linux-mips.org/pub/linux/mips/doc/NCR/NCR89C100.txt)

## Note/TODO

WANTED: "NCR SBus I/O Chipset Data Manual" as it should provide more complete documetation of these Macio/Slavio chips

The System technical manuals often include some detailed information about programming the perpherials the Force computer and 3gx manuals look to be good references.

QEMU by default emualtes a sparcstation 5 so a system almost exactly like the sparcbook 3 with the exception of the graphics card being different TCX or GX Note that QEMU only emulates the TCX graphics adapter at the moment. The 8bit GX adapter is probably the most common on real hardware however with several variations some with more video memory.

Retrieved from "<https://wiki.osdev.org/index.php?title=Sparc_Hardware_Docs&oldid=29128>"
