---
title: "VirtualBox"
date: "23 January 2019, at 18:58."
---

| [Emulators](Emulators.md "Emulators") |
| --- |
| PC Emulators |
| [Bochs](Bochs.md "Bochs")  [QEMU](QEMU.md "QEMU") |
| PC Virtual Machine Monitors |
| [KVM](../../Uncategorized/KVM.md "KVM")  [Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC")  VirtualBox  [VMware](VMware.md "VMware") |
| PowerPC Emulators |
| [PearPC](../../Uncategorized/PearPC.md "PearPC") |

**VirtualBox** is a virtual machine monitor produced by Oracle (previously Sun Microsystems). It is largely open-source (GPL) with a few feature packs that are closed source. It is very easy to use and has good support for many host and guest platforms.

## Contents

* [1 Features](VirtualBox.md)
* [2 64-bit guest](VirtualBox.md)
* [3 Virtualized Hardware](VirtualBox.md)
  + [3.1 Audio](VirtualBox.md)
  + [3.2 Chipset](VirtualBox.md)
  + [3.3 Networking](VirtualBox.md)
* [4 Guest Additions](VirtualBox.md)
* [5 See Also](VirtualBox.md)
  + [5.1 External Links](VirtualBox.md)
  + [5.2 Issues](VirtualBox.md)

## Features

* It has very good documentation so it is very easy to use out of the box.
* VirtualBox supports booting from real media or images of floppies and CD/DVD-ROM's.
* It also [supports debugging](http://www.virtualbox.org/manual/ch12.html#id356590).
* The ability to access host USB drives.

You are able to also use features of the host operating system where applicable. Some features make using the guest OS easier. For example, "pointer integration" (which allows you to move the cursor between the host OS and certain guest OS's seamlessly).

## 64-bit guest

To run a 64-bit guest OS on a 32-bit or 64-bit host, the CPU *must* support virtualization (AMD-V or Intel VT-x) and nested paging (AMD RVI or Intel EPT), and must have these features enabled in the BIOS and the VirtualBox machine configuration. The VirtualBox developers didn't implement software virtualization for 64-bit hosts since most modern CPUs support hardware virtualization, and sofware virtualization would be too slow and memory consuming (especially on 32-bit hosts). If your CPU doesn't support virtualization or nested paging, then you can use [QEMU](QEMU.md "QEMU"), [Bochs](Bochs.md "Bochs") or [VMware Player](VMware.md "VMware") as these support 64-bit guests without hardware virtualization.

To see which virtualization features are present and enabled for VirtualBox, run your virtual machine and hover with the mouse over the V icon in the bottom bar.

## Virtualized Hardware

VirtualBox supports the virtualization of the following hardware:

### Audio

* [Intel AC'97](../../Hardware_&_Drivers/Other_Hardware/AC97.md "AC97")
* [Intel HD Audio](../../Hardware_&_Drivers/Other_Hardware/Intel_High_Definition_Audio.md "Intel High Definition Audio")
* [Creative Sound Blaster 16](../../Hardware_&_Drivers/Other_Hardware/Sound_Blaster_16.md "Sound Blaster 16")

### Chipset

* Intel PIIX3
* Intel ICH9

### Networking

* [AMD PCNet PCI II (AM79C970A)](../../Uncategorized/AMD_PCNET.md "AMD PCNET")
* [AMD PCNet FAST III (AM79C973)](../../Uncategorized/AMD_PCNET.md "AMD PCNET")
* [Intel PRO/1000 MT Desktop (82540EM)](../../Hardware_&_Drivers/Network/Intel_8254x.md "Intel 8254x")
* [Intel PRO/1000 T Server (82543GC)](../../Hardware_&_Drivers/Network/Intel_8254x.md "Intel 8254x")
* [Intel PRO/1000 MT Server (82545EM)](../../Hardware_&_Drivers/Network/Intel_8254x.md "Intel 8254x")
* Paravirtualized networking (through [KVM's](../../Uncategorized/KVM.md "KVM") 'virtio' networking drivers)

## Guest Additions

:   *Main article:* [VirtualBox\_Guest\_Additions](VirtualBox_Guest_Additions.md "VirtualBox Guest Additions")

VirtualBox offers many features to integrate the user experience of the guest operating system more easily into the host operating system. These features include;

* Shared drag and drop capability.
* Mounting shared directories on the host in the client.
* Seamless mouse pointer integration.
* Seamless window blending.
* Shared clipboard.
* Detecting the size of the VirtualBox window.
* 2D and 3D acceleration.

All of the official VirtualBox documentation either targets end-users installing guest operating systems or people developing VirtualBox. Documentation for people developing for VirtualBox's virtual hardware is virtually non existent.
The best reference you have available is the source code for the guest additions for FreeBSD, Linux, OS2, Solaris, and Windows. The source code can be found on the VirtualBox SVN respository under [/vbox/trunk/src/VBox/Additions](https://www.virtualbox.org/browser/vbox/trunk/src/VBox/Additions/).

The ability to enable certain guest features depends on the value of the "Guest OS" property. For example, the option to enable 3d acceleration doesn't become available unless the "Guest OS" property is set to Windows. Changing the "Guest OS" merely changes the recommended settings and what extended features are available; it does not change the behaviour of the virtual machine.

## See Also

### External Links

* [VirtualBox HomePage](http://www.virtualbox.org)
* [Wikipedia page on VirtualBox](https://wikipedia.org/wiki/VirtualBox "wikipedia:VirtualBox")

### Issues

* [User turdus identified a bug in long mode](http://forum.osdev.org/viewtopic.php?t=24932)
* More recently, [9front](http://9front.org/) users found strange behaviour: Some emulated hardware (e.g. NIC, important to 9front,) works in one revision, but not in the next. (E.g. it works in version X.Y.39 but not X.Y.87.) 9front works fine with real hardware of the same type.

Retrieved from "<https://wiki.osdev.org/index.php?title=VirtualBox&oldid=23255>"
