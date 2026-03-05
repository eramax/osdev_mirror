---
title: "USB Flash Memory"
date: "9 July 2023, at 21:27."
---

People can save and move data from one computer to another using USB flash disks. If you have a USB port and want to access USB flash disks, then you need a [USB](../../Hardware_&_Drivers/Bus/USB.md "USB") driver.

## Contents

* [1 For the EHCI controller](USB_Flash_Memory.md)
  + [1.1 Initialize the controller](USB_Flash_Memory.md)
  + [1.2 Find devices](USB_Flash_Memory.md)
  + [1.3 Prepare devices](USB_Flash_Memory.md)
  + [1.4 Read/write](USB_Flash_Memory.md)
* [2 See Also](USB_Flash_Memory.md)
  + [2.1 External Links](USB_Flash_Memory.md)

## For the [EHCI](../../Uncategorized/EHCI.md "EHCI") controller

EHCI is probably the most supported USB controller in hobby operating systems.

#### Initialize the controller

After finding the controller, you have to initialize it. Implementations may vary from OS to OS, but the basic line is the same.

* Enable Bus Master and Memory Space
* Save Base Address
* Save Operational Base Address
* Save Extended Capabilities Pointer
* Check if Extended Capabilities Pointer < 40; if true, skip this step
  + Check if BIOS owns the controller; if true, get ownership
* Stop and reset the controller (but **not** start)
* Setup Queue Head
* Start the controller

#### Find devices

* Scan USB ports for connected devices; if false, go to next port
* Check if low speed; if true, go to next port (mass-storage devices are hi-speed)
* Reset and enable the port which contains the device.

#### Prepare devices

* Get device-configuration-interface-endpoint descriptors.
  + Check if the device is mass-storage class
  + Check if the device responds to [SCSI](../../Hardware_&_Drivers/Storage/SCSI.md "SCSI") commands
  + Check if the protocol is Bulk-Only
  + If all above true, proceed
* Assign unique USB address and use it from now
* Assign device configuration (usually got from configuration descriptor)
* Get and use endpoints from endpoint descriptor
* Send Inquiry Command
* Send Test Unit Ready Command
* Send Read Capacity Command

#### Read/write

Only after those steps, request read and write commands.

## See Also

#### External Links

* [TatOS website](https://code.google.com/p/tatos/) — a hobby operating system the main feature of which is a driver for USB flash drives.

Retrieved from "<https://wiki.osdev.org/index.php?title=USB_Flash_Memory&oldid=28092>"
