---
title: "Go"
date: "10 February 2025, at 07:47."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Go&action=edit) to it. |  |

**Go** (also called **Go-lang**) is a language developed at Google. It was never designed to be a bare metal language, but with some tricks you can compile a kernel with it.

## Contents

* [1 Operating System Development](#operating-system-development)
* [2 Projects](#projects)
* [3 See Also](#see-also)
* [4 External Links](#external-links)

## Operating System Development

Go has a comparable amount of runtime to C and C++, and the language needs some callbacks in order to work. Most notably Go can't convert an integer into a pointer (which is trivial in C and very important in a kernel), you'll have to write a small Assembly wrapper for that. Expect the need for creating wrappers just like that to workaround the language and make suitable for bare metal. Some of the projects below simply use [C](C.md "C") for the parts which cannot be written in Go natively ([Multiboot header](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") being one of them).

Details were discussed at GolangUK2017 talk "Bare Metal Gophers: Can you write a kernel in Go?", see [slides here](https://speakerdeck.com/achilleasa/bare-metal-gophers-can-you-write-an-os-kernel-in-go).

At the 36th Chaos Communication Congress in 2019 a full framework for bare metal Go development was released, see [talk](https://www.youtube.com/watch?v=4QircrJjEtQ) and [slides](https://github.com/abarisani/abarisani.github.io/tree/master/research/tamago), the TamaGo framework currently supports several ARM unikernels and also support AMD64 KVM bare metal execution.

## Projects

* [Bare Metal Gophers](https://github.com/achilleasa/bare-metal-gophers) - code repository for the talk (does not compile with latest Go compiler)
* [TamaGo](https://github.com/usbarmory/tamago) - a complete bare metal Go for AMD64/ARM/RISC-V processors
* [EggOS](https://github.com/icexin/eggos) - a fairly complete environment to run Go applications on bare metal (some parts written in C)
* [Goose](https://github.com/tgascoigne/goose) - the bare minimum environment and a protected mode "Hello World" kernel in Go
* [mykernel](https://gitlab.com/bztsrc/bootboot/tree/master/mykernel/go) a simplistic, long mode "Hello World" kernel in Go

## See Also

* [Go Bare Bones](../../Misc_&_Community/Tutorials/Go_Bare_Bones.md "Go Bare Bones")
* [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT") loader has an example 64 bit higher half kernel in Go

## External Links

* [Go homepage](https://golang.org/)
* [Bare Metal Gophers: Can you write a kernel in Go?](https://speakerdeck.com/achilleasa/bare-metal-gophers-can-you-write-an-os-kernel-in-go)
* [Go lang news on EggOS](https://golangnews.org/2020/10/a-go-unikernel-running-on-x86-bare-metal/)

Retrieved from "<https://wiki.osdev.org/index.php?title=Go&oldid=29392>"
