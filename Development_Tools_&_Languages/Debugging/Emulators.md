---
title: "Emulators"
date: "24 April 2014, at 05:34."
---

| Emulators |
| --- |
| PC Emulators |
| [Bochs](Bochs.md "Bochs")  [QEMU](QEMU.md "QEMU") |
| PC Virtual Machine Monitors |
| [KVM](../../Uncategorized/KVM.md "KVM")  [Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC")  [VirtualBox](VirtualBox.md "VirtualBox")  [VMware](VMware.md "VMware") |
| PowerPC Emulators |
| [PearPC](../../Uncategorized/PearPC.md "PearPC") |

An emulator is a device, computer program, or system that accepts the same inputs and produces the same outputs of another device, computer program or system.

Emulators are available for everything from running Windows on the Mac OS to running Game Boy games on PS3s. In the context of kernel development however we want a generic emulator which emulates the environment you would like your kernel to run in.

## Contents

* [1 Emulation Packages](Emulators.md)
  + [1.1 QEMU](Emulators.md)
  + [1.2 Bochs](Emulators.md)
  + [1.3 Oracle VirtualBox](Emulators.md)
  + [1.4 Microsoft Virtual PC](Emulators.md)
  + [1.5 CPCE](Emulators.md)
  + [1.6 PearPC](Emulators.md)
  + [1.7 YAPE](Emulators.md)
* [2 See Also](Emulators.md)
  + [2.1 External Links](Emulators.md)

## Emulation Packages

### QEMU

[QEMU](QEMU.md "QEMU") is operated from the command line with the parameters used to specify the hardware environment of the system and also to link to the image which holds your kernel binary. It's available for Linux and Windows (the later as 'kqemu').

A simple command to run a floppy image would be:

```
qemu -fda floppy.img
```

You can use Ctrl+Alt to release the cursor (while captured) and can use Ctrl+Alt+F to toggle fullscreen. There are further parameters available for use:

| heading | heading |
| --- | --- |
| HDD Image/Device *path* | `-hda path` |
| CD Image/Device *path* | `-cdrom path` |
| Boot Device x(if not default) | `-boot x` |
| (x)MB RAM | `-m x` |
| Localized Time | `-localtime` |
| USB Support | `-usb` |
| Start in Full-Screen | `-full-screen` |

### Bochs

[Bochs](Bochs.md "Bochs") supports a variety of features, all of which can be carefully customized with command line switches or a settings file. It can emulate a PC with VBE, NE2000, and Sound Blaster 16. It also has a built-in debugger which can be useful for testing and debugging your kernel. Bochs can emulate CPUs with support for SMP and x86-64. However, Bochs itself does not use threading and the emulation is not *virtualized*, so you can expect slow and CPU-intensive emulation. Bochs is available for Linux and Windows and is free and open source.

### Oracle VirtualBox

[VirtualBox](VirtualBox.md "VirtualBox") is a desktop VM package.

### Microsoft Virtual PC

[Microsoft Virtual PC](../../Uncategorized/Microsoft_Virtual_PC.md "Microsoft Virtual PC") is a desktop VM package.

### CPCE

CPCE is an Amstrad emulator, see the [official CPCE website](http://cpce.emuunlim.com/) for installation and usage instructions.

### PearPC

PearPC is a [PowerPC](../../Architecture/Other_Architectures/PowerPC_Overview.md "PowerPC Overview") emulator, an [in-depth tutorial](http://pearpcguide.tripod.com) on how to setup the PearPC emulator with a PowerPC Mac OS install is available. (Pop-up blocker installed recommended!)

### YAPE

[YAPE](http://yape.homeserver.hu) is a Commodore emulator.

## See Also

### External Links

* [A website filled with emulators from many platforms](http://www.emulators.com/)
* [Quick Qemu Tutorial](http://gablog.eu/online/node/39)
* [Qemu Forum](http://qemu-forum.ipi.fi)
* [A good list of ARM emulators](http://www.thefreecountry.com/emulators/arm.shtml)

Retrieved from "<https://wiki.osdev.org/index.php?title=Emulators&oldid=16270>"
