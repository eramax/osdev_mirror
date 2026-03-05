---
title: "Protected Mode"
date: "18 September 2025, at 04:13."
---

**Protected mode** is the main operating mode of modern Intel processors (and clones) since the 80286 (16 bit). On 80386s and later, the 32 bit Protected Mode allows working with several virtual address spaces, each of which has a maximum of 4GB of addressable memory; and enables the system to enforce strict memory and hardware I/O protection as well as restricting the available instruction set via [Rings](../../Uncategorized/Security.md "Security").

A CPU that is initialized by the [BIOS](../../Booting_&_Firmware/Firmware/BIOS.md "BIOS") starts in [Real Mode](Real_Mode.md "Real Mode"). Enabling Protected Mode unleashes the real power of your CPU. However, it will prevent you from using most of the BIOS interrupts, since these work in Real Mode (unless you have also written a [V86](Virtual_8086_Mode.md "Virtual 8086 Mode") monitor).

## Contents

* [1 Entering Protected Mode](Protected_mode.md)
* [2 See Also](Protected_mode.md)
  + [2.1 Articles](Protected_mode.md)
  + [2.2 External Links](Protected_mode.md)

## Entering Protected Mode

Before switching to protected mode, you must:

* Disable interrupts, including [NMI](../../OS_Development_&_Theory/Interrupts/Non_Maskable_Interrupt.md "Non Maskable Interrupt") (as suggested by Intel Developers Manual).
* Enable the [A20 Line](A20_Line.md "A20 Line").
* Load the [Global Descriptor Table](Global_Descriptor_Table.md "Global Descriptor Table") with segment descriptors suitable for code, data, and stack.

Whether the CPU is in Real Mode or in Protected Mode is defined by the lowest bit of the CR0 or MSW register.

This example loads a descriptor table into the processor's GDTR register, and then sets the lowest bit of CR0:

```
cli            ; disable interrupts
lgdt [gdtr]    ; load GDT register with start address of Global Descriptor Table
mov eax, cr0 
or al, 1       ; set PE (Protection Enable) bit in CR0 (Control Register 0)
mov cr0, eax

; Perform far jump to selector 08h (offset into GDT, pointing at a 32bit PM code segment descriptor) 
; to load CS with proper PM32 descriptor)
jmp 08h:PModeMain

PModeMain:
; load DS, ES, FS, GS, SS, ESP
```

## See Also

### Articles

* [Real Mode](Real_Mode.md "Real Mode")
* [Virtual 8086 Mode](Virtual_8086_Mode.md "Virtual 8086 Mode")

### External Links

* <http://www.osdever.net/tutorials/view/the-world-of-protected-mode> - very good tutorial on how to enter protected mode
* [OSRC: protected mode](https://web.archive.org/web/20130324180230/http://www.nondot.org/sabre/os/articles/ProtectedMode/)
* <https://web.archive.org/web/20130512092408/http://home.swipnet.se/smaffy/asm/info/embedded_pmode.pdf> - pragmatic tutorial on protected mode
* <http://www.brokenthorn.com/Resources/OSDev8.html>
* [Protected mode Wikipedia page](https://wikipedia.org/wiki/Protected_mode "wikipedia:Protected mode")
* <http://members.tripod.com/protected_mode/alexfru/pmtuts.html> - PMode tutorials in C & Asm

Retrieved from "<https://wiki.osdev.org/index.php?title=Protected_Mode&oldid=29662>"
