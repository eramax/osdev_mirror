---
title: "VMWare SVGA-II"
date: "9 July 2023, at 04:02."
---

The VMware SVGA-II device is a graphics card simulated by [VMware](VMware.md "VMware") and [QEMU](QEMU.md "QEMU"). It is a [PCI](../../Hardware_&_Drivers/Bus/PCI.md "PCI") [SVGA](https://wiki.osdev.org/index.php?title=SVGA&action=edit&redlink=1 "SVGA (page does not exist)")-compatible graphics card that implements 2D and 3D acceleration as well as hardware cursor support.

## Contents

* [1 Hardware Detection](#hardware-detection)
* [2 I/O Ports](#io-ports)
* [3 Internal Registers](#internal-registers)
* [4 Initialising the Device](#initialising-the-device)
* [5 Capabilities](#capabilities)
* [6 Using the FIFO](#using-the-fifo)
* [7 Setting a new Mode](#setting-a-new-mode)
* [8 2D Acceleration](#2d-acceleration)
* [9 3D Acceleration](#3d-acceleration)
* [10 Official Developer Kit](#official-developer-kit)

## Hardware Detection

The procedure of detecting its presence is by detecting if there is a PCI device with the vendor ID 0x15AD and the device ID 0x0405 on the bus.

## I/O Ports

The base I/O port (SVGA\_PORT\_BASE) is not fixed. The driver has to substract 1 from the BAR0 in the PCI configuration to get it.
The following port offsets are exposed by the device:

* **SVGA\_INDEX** (offset 0)
* **SVGA\_VALUE** (offset 1)
* **SVGA\_BIOS** (offset 2)
* **SVGA\_IRQSTATUS** (offset 8)

## Internal Registers

Although there are more registers (all shown in the Official Developer Kit linked below), the most important ones are:

* **SVGA\_REG\_ID** (0) - register used to negociate specification ID
* **SVGA\_REG\_ENABLE** (1) - flag set by the driver when the device should enter SVGA mode
* **SVGA\_REG\_WIDTH** (2) - current screen width
* **SVGA\_REG\_HEIGHT** (3) - current screen height
* **SVGA\_REG\_MAX\_WIDTH** (4) - maximum supported screen width
* **SVGA\_REG\_MAX\_HEIGHT** (5) - maximum supported screen height
* **SVGA\_REG\_BPP** (7) - current screen bits per pixel
* **SVGA\_REG\_FB\_START** (13) - address in system memory of the frame buffer
* **SVGA\_REG\_FB\_OFFSET** (14) - offset in the frame buffer to the visible pixel data
* **SVGA\_REG\_VRAM\_SIZE** (15) - size of the video RAM
* **SVGA\_REG\_FB\_SIZE** (16) - size of the frame buffer
* **SVGA\_REG\_CAPABILITIES** (17) - device capabilities
* **SVGA\_REG\_FIFO\_START** (18) - address in system memory of the FIFO
* **SVGA\_REG\_FIFO\_SIZE** (19) - FIFO size
* **SVGA\_REG\_CONFIG\_DONE** (20) - flag to enable FIFO operation
* **SVGA\_REG\_SYNC** (21) - flag set by the driver to flush FIFO changes
* **SVGA\_REG\_BUSY** (22) - flag set by the FIFO when it's processed

Reading or writing to an internal register is very easy. The driver has to write a long to the port **SVGA\_PORT\_BASE** + **SVGA\_INDEX** corresponding to the register index then write the data or read it from the port **SVGA\_PORT\_BASE** + **SVGA\_VALUE**.

## Initialising the Device

The procedure of initialisation is:

* Detect the device on the PCI bus (vendor 0x15AD, device 0x0405)
* Enable memory, I/O and bus mastering by ORing the command field (in the PCI configuration) with 0x7;
* Calculate the I/O base port from substracting 1 from the PCI BAR0.
* Set the **SVGA\_REG\_ID** register to 0x90000002 (indicate latest specification ID)
* Check if it is supported by reading back the register and comparing the result
* Read the frame buffer and FIFO addresses from the registers **SVGA\_REG\_FB\_START** and **SVGA\_REG\_FIFO\_START**
* Read the frame buffer offset and the capabilities field from the registers **SVGA\_REG\_FB\_OFFSET** and **SVGA\_REG\_CAPABILITIES**
* Read the FIFO size from the register **SVGA\_REG\_FIFO\_SIZE**
* Identity map the FIFO memory
* Initialise the FIFO (explained in next chapter)
* Write 1 to **SVGA\_REG\_ENABLE**

## Capabilities

## Using the FIFO

The FIFO is an array of 32-bit elements which is filled by the driver with commands that the device has to execute.

TODO: write something about every command
The supported FIFO commands are:

* **SVGA\_CMD\_UPDATE** (1) -> Update the screen; Operands: startX, startY, width, height
* **SVGA\_CMD\_RECT\_COPY** (3) -> Copy a rectangle from one area of the visible frame buffer to another; Operands: srcX, srcY, destX, destY, width, height (Requires **SVGA\_CAP\_RECT\_COPY**)
* **SVGA\_CMD\_DEFINE\_CURSOR** (19)
* **SVGA\_CMD\_DEFINE\_ALPHA\_CURSOR** (22)
* **SVGA\_CMD\_UPDATE\_VERBOSE** (25) -> Just like **SVGA\_CMD\_UPDATE** but adds another operand named reason
* **SVGA\_CMD\_FRONT\_ROP\_FILL** (29)
* **SVGA\_CMD\_FENCE** (30)
* **SVGA\_CMD\_ESCAPE** (33)
* **SVGA\_CMD\_DEFINE\_SCREEN** (34)
* **SVGA\_CMD\_DESTROY\_SCREEN** (35)
* **SVGA\_CMD\_DEFINE\_GMRFB** (36)
* **SVGA\_CMD\_BLIT\_GMRFB\_TO\_SCREEN** (37)
* **SVGA\_CMD\_BLIT\_SCREEN\_TO\_GMRFB** (38)
* **SVGA\_CMD\_ANNOTATION\_FILL** (39)
* **SVGA\_CMD\_ANNOTATION\_COPY** (40)
* **SVGA\_CMD\_DEFINE\_GMR2** (41)
* **SVGA\_CMD\_REMAP\_GMR2** (42)

To write a command, the driver has to first sequentially write its ID and then the operands to the FIFO.

The FIFO has many registers that the driver can mess with (293). The most important ones are:

* **SVGA\_FIFO\_MIN** (0) - start of command queue
* **SVGA\_FIFO\_MAX** (1) - end of command queue
* **SVGA\_FIFO\_NEXT\_CMD** (2) - next command (offset in bytes)
* **SVGA\_FIFO\_STOP** (3) - todo: explain what SVGA\_FIFO\_STOP does

Writing/reading to/from those is as easy as to write/read data to/from the FIFO address + register index.

To initialise the FIFO, the driver has to:

* Set **SVGA\_FIFO\_MIN**, **SVGA\_FIFO\_NEXT\_CMD** and **SVGA\_FIFO\_STOP** registers to 293 \* 4 (point right after the 293 32-bit registers)
* Set **SVGA\_FIFO\_MAX** to the FIFO size
* Set **SVGA\_REG\_CONFIG\_DONE** to 1

To sequentially write data to the FIFO the driver has to:

* Write the data to the FIFO address + value of **SVGA\_FIFO\_NEXT\_CMD** (Warning! SVGA\_FIFO\_NEXT\_CMD provides the offset in **bytes**)
* Increment **SVGA\_FIFO\_NEXT\_CMD** by 4

## Setting a new Mode

To set a new mode the driver has to:

* Write the new width, height and bits per pixel values to the coresponding registers (**SVGA\_REG\_WIDTH**,**SVGA\_REG\_HEIGHT**,**SVGA\_REG\_BPP**)
* Read again the frame buffer offset from **SVGA\_REG\_FB\_OFFSET**
* Set **SVGA\_REG\_ENABLE** to 1

## 2D Acceleration

## 3D Acceleration

## Official Developer Kit

[VMware SVGA Device Developer Kit](https://sourceforge.net/p/vmware-svga/git/ci/master/tree)

Retrieved from "<https://wiki.osdev.org/index.php?title=VMWare_SVGA-II&oldid=27868>"
