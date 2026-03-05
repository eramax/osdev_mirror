---
title: "ARM Integrator-CP Bare Bones"
date: "10 September 2018, at 03:27."
---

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

*In this tutorial we are going to compile a simple kernel for the ARM Integrator-CP board and boot it.*

## Contents

* [1 Required Tools](ARM_Integrator-CP_Bare_Bones.md)
* [2 start.s](ARM_Integrator-CP_Bare_Bones.md)
* [3 main.c](ARM_Integrator-CP_Bare_Bones.md)
* [4 link.ld](ARM_Integrator-CP_Bare_Bones.md)
* [5 Booting](ARM_Integrator-CP_Bare_Bones.md)
* [6 Links](ARM_Integrator-CP_Bare_Bones.md)

## Required Tools

For this tutorial you'll need:

* A [cross compiler](../../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") environment for ARM, minimally arm-elf-as, arm-elf-gcc and arm-elf-ld
* QEMU - to test the kernel (Unless of course you have a spare Integrator-CP board hanging around)

You should also have read [Getting Started](Getting_Started.md "Getting Started") and [Beginner Mistakes](../../Uncategorized/Beginner_Mistakes.md "Beginner Mistakes"). You should also have a reasonable knowledge of ARM assembly by this point, though in this example there isn't much assembly to understand anyway.

## start.s

This is the assembly file, most of it isn't that hard to understand.

```
interrupt_vector_table:
    b . @ Reset
    b . 
    b . @ SWI instruction
    b . 
    b .
    b .
    b .
    b .

.comm stack, 0x10000 @ Reserve 64k stack in the BSS
_start:
    .globl _start
    ldr sp, =stack+0x10000 @ Set up the stack
    bl main @ Jump to the main function
1: 
    b 1b @ Halt
```

Assemble with:

```
 arm-elf-as -o start.o start.s
```

## main.c

Now we get to the interesting part. We're going to display some characters via the serial port, those characters being "hello, world!" of course.

```
#define SERIAL_BASE 0x16000000
#define SERIAL_FLAG_REGISTER 0x18
#define SERIAL_BUFFER_FULL (1 << 5)

void putc (char c)
{
    /* Wait until the serial buffer is empty */
    while (*(volatile unsigned long*)(SERIAL_BASE + SERIAL_FLAG_REGISTER) 
                                       & (SERIAL_BUFFER_FULL));
    /* Put our character, c, into the serial buffer */
    *(volatile unsigned long*)SERIAL_BASE = c;

    /* Print a carriage return if this is a newline, as the cursor's x position will not reset to 0*/
    if (c == '\n')
    {
        putc('\r');
    }
}

void puts (const char * str)
{
    while (*str) putc (*str++);
}

int main (void)
{
    puts ("hello, world!\n");
    return 0;
}
```

Compile this with:

```
arm-elf-gcc -Wall -Wextra -Werror -nostdlib -nostartfiles -ffreestanding -std=gnu99 -c main.c
```

## link.ld

```
ENTRY (_start)

SECTIONS
{
    . = 0;
    .text : { *(.text*) *(.rodata*) }
    .data : { *(.data*) }
    .bss : { *(.bss*) *(COMMON*) }
}
```

Now we link everything using:

```
arm-elf-ld -T link.ld -o kernel start.o main.o
```

## Booting

Boot everything using:

```
qemu-system-arm -m 128 -kernel kernel -serial stdio
```

Here is the output:
[![Qemuarmhello.png](../../assets/images/Qemuarmhello.png)](File/Qemuarmhello.png)

## Links

* [Integrator/CP Reference Manual](http://infocenter.arm.com/help/topic/com.arm.doc.dui0159b/DUI0159B_integratorcp_1_0_ug.pdf)
* [UART PL011 (Serial Port) Technical Reference Manual](http://infocenter.arm.com/help/topic/com.arm.doc.ddi0183f/DDI0183.pdf)
* [Hello world for bare metal ARM using QEMU](http://balau82.wordpress.com/2010/02/28/hello-world-for-bare-metal-arm-using-qemu/)

Retrieved from "<https://wiki.osdev.org/index.php?title=ARM_Integrator-CP_Bare_Bones&oldid=22753>"
