---
title: "Rust"
date: "10 May 2025, at 15:28."
---

**Rust** is a systems language sponsored by Mozilla, focused on three things: safety, speed, and concurrency. It accomplishes many of these goals through strong compile-time checks, allowing for very little overhead at runtime. Performance is comparable to C or C++, while being free of many of the problems caused by things like dangling pointers, buffer overflows, and iterator invalidation.

While Rust is very much a "curly-brace" language, it also takes many cues from ML. Almost everything is an expression, and there is a very strong type system including sum types and powerful generics.

Rust provides a mechanism to subvert its safety checks when necessary, by adding an 'unsafe' annotation to portions of your code. This allows you full access to raw pointers, while controlling exactly how they are used. Often, Rust code that uses unsafe will do so as an implementation detail, allowing for them to expose a safe interface.

## Contents

* [1 Operating System Development](#operating-system-development)
* [2 Active Projects](#active-projects)
* [3 Past Projects](#past-projects)
* [4 Libraries](#libraries)
* [5 See Also](#see-also)

## Operating System Development

Rust has a comparable amount of runtime to C and C++, and has set up its standard library to be amenable towards OS development. Specifically, the standard library (std) consists of two smaller parts: core and alloc. Core consists of the primitive, platform-independent components of the standard library. It doesn't include things like allocation, threading, and other higher-level features. Alloc is used for managing heap allocations, smart pointers, and simple data collections. Std builds on top of core and alloc to add other OS dependent features, such as files and processes. Using only core and alloc instead of std is as easy as adding the **no\_std** annotation to your main source file.

Every Rust compiler is a cross-compiler, which makes setup easier.

## Active Projects

* [A mature POSIX OS](https://github.com/Andy-Python-Programmer/aero)
* ["Writing an OS in Rust"](https://os.phil-opp.com/)
* [Tutorial: RISC-V OS using Rust](https://osblog.stephenmarz.com/)
* [Meaty Bare-Bones](https://github.com/thepowersgang/rust-barebones-kernel)
* [core-os-riscv](https://github.com/skyzh/core-os-riscv)
  + An xv6-like operating system
  + RISC-V based with multi-core support
* [Tifflin](https://github.com/thepowersgang/rust_os)
  + Multiboot image for x86\_64
  + has VFS and userland
* [Redox](http://www.redox-os.org)
  + One of the largest and most active Rust OS projects
* [Tock](https://www.tockos.org)
  + optimized for embedded devices
  + isolates drivers and applications
* [intermezzOS](http://intermezzos.github.io/)
  + Small kernel + book, specifically for learning OSDev through Rust
  + on hiatus indefinitely
* [Ryanra's RustOS](https://github.com/ryanra/RustOS)
  + Uses libcore/collections/alloc
* [QuiltOS](https://github.com/QuiltOS/QuiltOS)
  + Forked from Ryanra's RustOS
  + Main goal is demoing OS Dev libraries written in Rust.
* [Rux](https://source.that.world/source/rux)
* [Nebulet](https://github.com/nebulet/nebulet)
  + Has an end goal of running [WebAssembly](WebAssembly.md "WebAssembly") in the kernel for a performance increase
* [Theseus](https://github.com/theseus-os/Theseus)
  + An experimental OS written in Rust
* [MOROS](https://github.com/vinc/moros)
  + A simple hobby OS with a text-based user interface
* [Nanvix](https://github.com/nanvix)
  + A microkernel-based research operating system written in Rust.

## Past Projects

Rust went through a long and public development process and used to have a significantly larger runtime. There were lots of experiments pre-1.0, thus these projects are of historical interest, but aren't guaranteed to run or even build.

* [RustBoot](https://github.com/charliesome/rustboot)
* [Quasar](https://github.com/LeoTestard/Quasar)
* [Rustic](https://github.com/miselin/rustic)
* [IronKernel](https://github.com/wbthomason/ironkernel)
* [Rustico](https://github.com/thiagopnts/rustico)
* [kRnl](https://github.com/Arcterus/kRnel)
* [rv6](https://github.com/mahrz/rv6)
* [Zinc](https://github.com/hackndev/zinc)

## Libraries

* [libx86](https://github.com/gz/rust-x86): Library to program x86 hardware.
* [x86\_64](https://github.com/rust-osdev/x86_64): Library to program x86\_64 hardware.
* [bootloader](https://github.com/rust-osdev/bootloader): A rust bootloader.
* [libcpu](https://github.com/Tobba/libcpu): Library to program CPUs. Now absorbed into libx86.
* [slabmalloc](https://github.com/gz/rust-slabmalloc): Low-level memory allocator for liballoc.
* [multiboot](https://github.com/gz/rust-multiboot): Library to read multiboot layout.
* [spin](https://github.com/mvdnes/spin-rs): Various synchronization primitives implemented with spinning. Closely mimics `std::sync`'s interface.
* [fringe](https://github.com/nathan7/libfringe): Context switching agnostic to how stacks are allocated.

## See Also

* [Rust Website](http://www.rust-lang.org/)
* [Operating Systems Development in Rust](https://github.com/rust-lang/rust-wiki-backup/blob/master/Operating-system-development.md)
* [Reenix: Implementing a Unix-like OS in Rust](http://scialex.github.io/reenix.pdf)
* [Writing an OS in Rust in tiny steps (Steps 1-5)](http://jvns.ca/blog/2014/03/12/the-rust-os-story/)
* [Rust Bare Bones](../../Misc_&_Community/Tutorials/Rust_Bare_Bones.md "Rust Bare Bones")
* [Blog Series: Writing an OS in Rust](http://os.phil-opp.com/)
* [Retarget your compiler so interrupts are not evil](http://www.randomhacks.net/2015/11/11/bare-metal-rust-custom-target-kernel-space/)
* [BOOTBOOT](../../Booting_&_Firmware/Bootloaders/BOOTBOOT.md "BOOTBOOT") loader has an example 64 bit higher half kernel in Rust
* [rust-osdev on GitHub](https://github.com/rust-osdev)

Retrieved from "<https://wiki.osdev.org/index.php?title=Rust&oldid=29515>"
