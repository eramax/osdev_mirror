---
title: "QEMU AArch64 Virt Bare Bones"
date: "9 July 2023, at 04:16."
---

[QEMU](../../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU") is a free and open source hardware emulator that supports multiple architecture, including [ARM](../../Architecture/ARM/ARM_Overview.md "ARM Overview"). QEMU has its own generic board mainly for virtualization usages, called virt. virt supports ARM and [RISC-V](../../Architecture/RISC-V/RISC-V.md "RISC-V") architecture.

In this tutorial, we'll write a basic kernel for QEMU virt board, specifically Aarch64.

## Contents

* [1 Prerequisites](QEMU_AArch64_Virt_Bare_Bones.md)
* [2 Code](QEMU_AArch64_Virt_Bare_Bones.md)
  + [2.1 boot.s](QEMU_AArch64_Virt_Bare_Bones.md)
  + [2.2 kernel.c](QEMU_AArch64_Virt_Bare_Bones.md)
  + [2.3 linker.ld](QEMU_AArch64_Virt_Bare_Bones.md)
* [3 Compiling the kernel](QEMU_AArch64_Virt_Bare_Bones.md)
* [4 Booting our kernel](QEMU_AArch64_Virt_Bare_Bones.md)
* [5 See also](QEMU_AArch64_Virt_Bare_Bones.md)

## Prerequisites

For this tutorial, you'll need

* An ARM cross-compiler toolchain
* QEMU, of course you'll need QEMU because this tutorial designed for QEMU virt.

## Code

Now we'll need to write some code for our little kernel.

### boot.s

```
.global _start
_start:
    ldr x30, =stack_top
    mov sp, x30
    bl kmain
    b .
```

### kernel.c

```
#include <stdint.h>

volatile uint8_t *uart = (uint8_t *) 0x09000000;

void putchar(char c) {
    *uart = c;
}

void print(const char *s) {
    while(*s != '\0') {
        putchar(*s);
        s++;
    }
}

void kmain(void) {
     print("Hello world!\n");
}
```

### linker.ld

```
ENTRY(_start)
SECTIONS {
    . = 0x40100000; /* RAM starts at 0x40000000 but if we ask to load the kernel there, QEMU will not load a DTB */
    .startup . : { boot.o(.text) }
    .text : { *(.text) }
    .data : { *(.data) }
    .bss : { *(.bss COMMON) }
    . = ALIGN(8);
    . += 0x1000; /* 4kB of stack memory */
    stack_top = .;
}
```

## Compiling the kernel

Now, we'll need to compile our kernel so we can boot it.

```
$ aarch64-elf-as boot.s -o boot.o
$ aarch64-elf-gcc -ffreestanding -c kernel.c -o kernel.o
$ aarch64-elf-ld -nostdlib -Tlinker.ld boot.o kernel.o -o kernel.elf
```

## Booting our kernel

Since our kernel is now compiled, we'll boot it with QEMU

```
$ qemu-system-aarch64 -machine virt -cpu cortex-a57 -kernel kernel.elf -nographic
Hello world!
```

## See also

* [ARM Overview](../../Architecture/ARM/ARM_Overview.md "ARM Overview")
* [Raspberry Pi Bare Bones](../../Architecture/ARM/Raspberry_Pi_Bare_Bones.md "Raspberry Pi Bare Bones")

Retrieved from "<https://wiki.osdev.org/index.php?title=QEMU_AArch64_Virt_Bare_Bones&oldid=27874>"
