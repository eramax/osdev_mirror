---
title: "D Bare Bones"
date: "1 July 2023, at 20:02."
---

|  |  |
| --- | --- |
| The factual accuracy of this article or section is [disputed](../../Uncategorized/Disputed_Pages.md "Category:Disputed Pages"). Please see the relevant discussion on the [talk page](D_Bare_Bones_1.md "Talk:D Bare Bones"). |  |

|  |
| --- |
| This tutorial needs to explain what the code does as tutorials are not just copy paste. You can help out by [editing](https://wiki.osdev.org/index.php?title=D_Bare_Bones&action=edit) this page to include more context to what the code does. |

|  |
| --- |
| **WAIT! Have you read [Getting Started](../../Misc_&_Community/Tutorials/Getting_Started.md "Getting Started"), [Beginner Mistakes](../../Uncategorized/Beginner_Mistakes.md "Beginner Mistakes"), and some of the related [OS theory](../../Uncategorized/OS_theory_1.md "Category:OS theory")?** |

| Difficulty level |
| --- |
| [Difficulty 1.png](../../Uncategorized/Difficulty_1.png.md) Beginner |

| [Kernel Designs](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](../../OS_Development_&_Theory/OS_Design/Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](../../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel")  [Hybrid Kernel](../../OS_Development_&_Theory/OS_Design/Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Nano/Picokernel](../../OS_Development_&_Theory/OS_Design/Nanokernel.md "Nanokernel")  [Cache Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Virtualizing Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Megalithic Kernel](../../OS_Development_&_Theory/OS_Design/Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](../../OS_Development_&_Theory/OS_Design/Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](../../OS_Development_&_Theory/OS_Design/Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](../../OS_Development_&_Theory/OS_Design/Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](../../OS_Development_&_Theory/OS_Design/Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

In this Tutorial we will write a kernel in the [D](../../Uncategorized/D.md "D") language and boot it.

## Contents

* [1 Preface](D_Bare_Bones.md)
* [2 Overview](D_Bare_Bones.md)
* [3 start.asm](D_Bare_Bones.md)
* [4 kernel.main.d](D_Bare_Bones.md)
* [5 linker.ld](D_Bare_Bones.md)
* [6 Further reading](D_Bare_Bones.md)

## Preface

The following tutorial assumes basic knowledge of a compiler, linker and assembler toolchain.
It also of course assumes prior knowledge of the D programming language.

## Overview

In this tutorial we will create a simple D kernel that prints 'D' on to the screen. The basic setup will consist of three files:

* start.asm
* kernel.main.d
* linker.ld

## start.asm

```
global start
extern kmain        ; Allow kmain() to be called from the assembly code
extern start_ctors, end_ctors, start_dtors, end_dtors

MODULEALIGN        equ        1<<0
MEMINFO            equ        1<<1
FLAGS              equ        MODULEALIGN | MEMINFO
MAGIC              equ        0x1BADB002
CHECKSUM           equ        -(MAGIC + FLAGS)

section .text      ; Next is the Grub Multiboot Header

align 4
MultiBootHeader:
       dd MAGIC
       dd FLAGS
       dd CHECKSUM

STACKSIZE equ 0x4000  ; 16 KiB if you're wondering

static_ctors_loop:
   mov ebx, start_ctors
   jmp .test
.body:
   call [ebx]
   add ebx,4
.test:
   cmp ebx, end_ctors
   jb .body

start:
       mov esp, STACKSIZE+stack

       push eax
       push ebx

       call kmain

static_dtors_loop:
   mov ebx, start_dtors
   jmp .test
.body:
   call [ebx]
   add ebx,4
.test:
   cmp ebx, end_dtors
   jb .body

    
cpuhalt:
       hlt
       jmp cpuhalt

section .bss
align 32

stack:
      resb      STACKSIZE
```

Assemble that with:

```
nasm -f elf -o start.o start.asm
```

## kernel.main.d

```
module kernel.main;
import core.volatile;
 
extern(C) void kmain(uint magic, uint addr) {
 
	ubyte* vidmem = cast(ubyte*)0xFFFF_8000_000B_8000; //Video memory address
 
	for (int i = 0; i < 80*25*2; i++) { //Loops through the screen and clears it
			volatileStore(vidmem + i, 0);
	}
 
	volatileStore(vidmem, 'D' & 0xFF); //Prints the letter D
	volatileStore(vidmem + 1, 0x07); //Sets the colour for D to be light grey (0x07)
 
	for (;;) { //Loop forever. You can add your kernel logic here

	}
}
```

You then compile that with:

```
gdc -fno-druntime -m32 -c kernel.main.d -o kernel.main.o -g
```

## linker.ld

```
OUTPUT_FORMAT(elf32-i386)
ENTRY (start)

SECTIONS{
    . = 0x00100000;

    .text :{
        code = .; _code = .; __code = .;
        *(.text)
        *(.rodata)
    }

    .rodata ALIGN (0x1000) : {
        *(.rodata)
    }

    .data ALIGN (0x1000) : {
        data = .; _data = .; __data = .;
        *(.data)
        start_ctors = .; *(.ctors)   end_ctors = .;
        start_dtors = .; *(.dtors)   end_dtors = .;
    }

    .bss : {
        sbss = .;
        bss = .; _bss = .; __bss = .;
        *(COMMON)
        *(.bss)
        ebss = .;
    }
    end = .; _end = .; __end = .;
}
```

Now finally you can link all of that with:

```
ld -melf_i386 -T linker.ld -o kernel.bin start.o kernel.main.o
```

Your kernel is now kernel.bin, and can now be booted by grub, or run in qemu:

```
qemu-system-i386 -kernel kernel.bin
```

Note the "-fno-druntime" argument above. This is how gdc spells the -betterC flag from other D compilers, and the "Better C" page of the D language reference explains how this limits the language. If you want to drop that you'll have to add the D runtime to your kernel.

Hopefully this has gotten you started on writing your operating system in the D programming language.

## Further reading

[Creating a minimal output to the console](D_Bare_Bones_II.md "D Bare Bones II")

[D BareBone with 64 bit and ldc2](../../Uncategorized/D_barebone_with_ldc2.md "D barebone with ldc2")

Retrieved from "<https://wiki.osdev.org/index.php?title=D_Bare_Bones&oldid=27840>"
