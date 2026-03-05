---
title: "Nwcc"
date: "9 July 2023, at 20:43."
---

## Contents

* [1 Nils Weller's C Compiler](#nils-wellers-c-compiler)
* [2 Using With Osdev](#using-with-osdev)
* [3 That's it?](#thats-it)
* [4 See Also](#see-also)
  + [4.1 External Links](#external-links)

## Nils Weller's C Compiler

nwcc is a small C compiler written by Nils Weller in his spare time. It can output gas, yasm, and nasm assembly output, and supports several architectures. Currently, it is not yet complete, and is missing several features including some that may be needed by osdev. (ie. bitfields) However, it does work and can compile itself. Moreover, it assembles to straight assembly; possibly giving the osdever more control over how his code is created. Note, however, that nwcc currently has not optimizations and therefore will not produce code as esteemed as [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC").

## Using With Osdev

Using nwcc for osdev is surprisingly easy. First, you have to compile your C sources like so:

`nwcc -arch=x86 kernel.c -nostdinc`

This instructs nwcc to cross-compile kernel.c to the x86 architecture and not to include any standard includes. (Although, the source seems identical without -nostdinc, but just to be safe.) Now, an important point here. When you instruct nwcc to cross-compile something, it does not invoke an assembler, so you are free to assemble yourself with whatever assembler nwcc is currently set to. (This can be adjusted with the -asm=x flag.) Being as such, this command will output kernel.asm; just waiting to be assembled.

`yasm -f elf kernel.asm -o kernel.o`

*Note: On my system. (An x86-64 Linux box.) nwcc **only** supports yasm and gas. So you may want to adjust some stuff here if you are using nasm.*

Yasm takes nwcc's output and assembles it to an object file. Not much to be said here.

`ld -m elf_i386 -T kernel.ld k_entry.o kernel.o`

*Note: k\_entry.o is assumed to be a kernel entry from your boot loader. Also, omit '-m elf\_i386' if not using a 64bit [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC")*

This then assembles and links your kernel according to your [LD](../Development_Tools_&_Languages/Toolchain/LD.md "LD") linker script and entry code.

## That's it?

Yeah, that's it. nwcc is looking to be a promising C compiler, without all of the bloat. \*\*cough\*\*[GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC")\*\*cough\*\* If you can get past some of its more unique features, you should be able to use it to make a small, clean os.

## See Also

### External Links

* <http://nwcc.sourceforge.net>
* <http://nwbintools.sourceforge.net>

Retrieved from "<https://wiki.osdev.org/index.php?title=Nwcc&oldid=28073>"
