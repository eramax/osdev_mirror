---
title: "ARMv7-A Bare Bones"
date: "10 September 2018, at 04:53."
---

|  |
| --- |
| This tutorial needs to explain what the code does as tutorials are not just copy paste. You can help out by [editing](https://wiki.osdev.org/index.php?title=ARMv7-A_Bare_Bones&action=edit) this page to include more context to what the code does. |

|  |
| --- |
| **WAIT! Have you read [Getting Started](Getting_Started.md "Getting Started"), [Beginner Mistakes](../../Uncategorized/Beginner_Mistakes.md "Beginner Mistakes"), and some of the related [OS theory](../../Uncategorized/OS_theory_1.md "Category:OS theory")?** |

| Difficulty level |
| --- |
| [Difficulty 1.png](../../Uncategorized/Difficulty_1.png.md) Beginner |

| [Kernel Designs](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](../../OS_Development_&_Theory/OS_Design/Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](../../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel")  [Hybrid Kernel](../../OS_Development_&_Theory/OS_Design/Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Nano/Picokernel](../../OS_Development_&_Theory/OS_Design/Nanokernel.md "Nanokernel")  [Cache Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Virtualizing Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Megalithic Kernel](../../OS_Development_&_Theory/OS_Design/Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](../../OS_Development_&_Theory/OS_Design/Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](../../OS_Development_&_Theory/OS_Design/Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](../../OS_Development_&_Theory/OS_Design/Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](../../OS_Development_&_Theory/OS_Design/Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

In this tutorial, you will write a basic ARM kernel and boot it. You will target the ARM
Versatile Express development board for the Cortex-A15.

## Contents

* [1 Rationale](ARMv7-A_Bare_Bones.md)
  + [1.1 Why ARMv7-A?](ARMv7-A_Bare_Bones.md)
  + [1.2 Why the Cortex-A15?](ARMv7-A_Bare_Bones.md)
  + [1.3 Why the Versatile Express?](ARMv7-A_Bare_Bones.md)
* [2 Toolchain](ARMv7-A_Bare_Bones.md)
* [3 Code](ARMv7-A_Bare_Bones.md)
* [4 Building and Running](ARMv7-A_Bare_Bones.md)
* [5 See Also](ARMv7-A_Bare_Bones.md)
  + [5.1 External Links](ARMv7-A_Bare_Bones.md)

## Rationale

### Why ARMv7-A?

ARMv7 is likely the last purely 32-bit iteration of the ARM architecture, so
processors based on it are likely to be supported the longest. The 'A' profile is
targeted at complex computing devices like smartphones, and is therefore of the
most interest to OS developers.

### Why the Cortex-A15?

Largely because it's the most powerful ARMv7-A processor supported by QEMU, and it
also has its own development board.

### Why the Versatile Express?

This board was designed by ARM Holdings as a prototyping board, so it makes sense
to target a relatively neutral platform built with the Cortex-A15 in mind.

## Toolchain

You will be using the [GNU Toolchain](https://wiki.osdev.org/index.php?title=GNU_Toolchain&action=edit&redlink=1 "GNU Toolchain (page does not exist)") for this, so go read [GCC Cross-Compiler](../../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") if you
haven't already. The target platform is `arm-none-eabi`. You will need at
least [GAS](../../Uncategorized/GAS.md "GAS"), [GCC](../../Development_Tools_&_Languages/Toolchain/GCC.md "GCC"), and [LD](../../Development_Tools_&_Languages/Toolchain/LD.md "LD"), but it is also suggested to have [GDB](../../Development_Tools_&_Languages/Debugging/GDB.md "GDB"), [Objcopy](https://wiki.osdev.org/index.php?title=Objcopy&action=edit&redlink=1 "Objcopy (page does not exist)"), and [Objdump](https://wiki.osdev.org/index.php?title=Objdump&action=edit&redlink=1 "Objdump (page does not exist)").

## Code

\_start.arm:

```
.global _start
_start:
    ldr sp, =STACK_TOP
    bl start
1:
    b 1b
.size _start, . - _start
```

start.c:

```
#include <stdint.h>
#define UART0_BASE 0x1c090000

void start() {
    *(volatile uint32_t *)(UART0_BASE) = 'A';
}
```

linker.ld:

```
ENTRY(_start)

SECTIONS {
    /* QEMU loads the kernel in Flash here. I strongly suggest you look at the
     * memory map provided in the CoreTile TRM (see below).
     */
    . = 0x80010000;

    /* Make sure our entry stub goes first */
    .stub   : { _start.o(.text) }
    .text   : { *(.text) }
    .rodata : { *(.rodata) }
    .data   : { *(.data) }
    .bss    : { *(.bss COMMON) }

    STACK_BASE = .;
    . += 0x10000;
    STACK_TOP = .;
}
```

## Building and Running

```
arm-none-eabi-as -march=armv7-a -mcpu=cortex-a15 _start.arm -o _start.o
arm-none-eabi-gcc -ffreestanding -Wall -Wextra -Werror -c start.c -o start.o
arm-none-eabi-ld -T linker.ld _start.o start.o -o kernel.elf
qemu-system-arm -M vexpress-a15 -cpu cortex-a15 -kernel kernel.elf -nographic
```

## See Also

### External Links

* [ARMv7 Cortex-A Series Programmer's Guide](http://infocenter.arm.com/help/index.jsp?topic=/com.arm.doc.subset.boards.express/index.html)
* [ARMv7-A Architecture Reference Manual](http://infocenter.arm.com/help/index.jsp?topic=/com.arm.doc.ddi0406c/index.html)
* [ARM Cortex-A15 Technical Reference Manual](http://infocenter.arm.com/help/index.jsp?topic=/com.arm.doc.ddi0406c/index.html)
* [CoreTile Express A-15 Technical Reference Manual](http://infocenter.arm.com/help/index.jsp?topic=/com.arm.doc.subset.boards.express/index.html)
* [Motherboard Express μATX Technical Reference Manual](http://infocenter.arm.com/help/index.jsp?topic=/com.arm.doc.subset.boards.express/index.html)

Retrieved from "<https://wiki.osdev.org/index.php?title=ARMv7-A_Bare_Bones&oldid=22796>"
