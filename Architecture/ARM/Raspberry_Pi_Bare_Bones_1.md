---
title: "Talk:Raspberry Pi Bare Bones"
date: "4 January 2018, at 05:27."
---

Love4boobies, I needed to change instances of "asm volatile" to "\_\_asm volaktile" even with "-std=c99". And yes, I did compile and test this before editing the wiki. I'm using arm-none-eabi version 2012.03.56 btw. --[Andreasbwagner](https://wiki.osdev.org/User:Andreasbwagner "User:Andreasbwagner") 16:38, 26 January 2013 (CST)

:   It should have been -std=gnu99 (or gnu89 even) -- "c99" effectively enables "-ansi" and so asm is indeed unavailable. I believe that the proper keyword to use here is \_\_asm\_\_, not \_\_asm which works fine, but is described as a "compatibility" one in the GCC docs. Or just enable GNU C extensions and use plain "asm". [Alexshpilkin](https://wiki.osdev.org/index.php?title=User:Alexshpilkin&action=edit&redlink=1 "User:Alexshpilkin (page does not exist)") 08:54, 30 August 2013 (CDT)

## Issues with toolchain and ABI mentions

Correct me if I'm way off here, but are there a few inaccuracies regarding the ABI in this text?

The article states that:

:   "QEMU you do not need to objcopy the kernel into a plain binary; QEMU also supports ELF kernels"

Since we're using the **arm-none-eabi** toolchain, we're not actually creating ELF executables in the first place. Maybe include some text surrounding what the purpose of using this particular toolchain is, and amend the text about the compiler targeting the **System V ABI**, isn't the ARM EABI entirely different? Maybe readers might benefit from a minor introductory paragraph to why they're **not** using ELF in this application.

This line is also redundant:

```
 arm-none-eabi-objcopy myos.elf -O binary myos.bin
```

As well as the script line for Qemu referencing an incorrectly named file. If there are no objections I'd be happy to make the necessary edits to amend these issues!
-- [Ajxs](https://wiki.osdev.org/User:Ajxs "User:Ajxs") 23:27, 3 January 2018 (CST)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Raspberry_Pi_Bare_Bones&oldid=22025>"
