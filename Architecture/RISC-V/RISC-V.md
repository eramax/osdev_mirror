---
title: "RISC-V"
date: "12 October 2023, at 17:54."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=RISC-V&action=edit) to it. |  |

Warning: Many parts of RISC-V are not yet final. Things can and will change! Look at the official specification for the most up-to-date information

---

RISC-V is not a single ISA, rather a meta-ISA. It defines basics and boundaries for a family of implementations.
The specification is published under a Creative Commons License and actively developed on [Github](RISC-V.md).
RISC-V seeks to address two problems with developing hardware processors: copyright (such as Arm's) hampering
educational and hobbyist processors, and the historical baggage associated with some architectures (such as x86) making those
architectures unwieldy to manufacture and design around.

An implementation consists of one of the [Base ISAs](RISC-V.md) and zero or more [Extensions](#extensions).

## Contents

* [1 Architecture](#architecture)
  + [1.1 Hardware Threads](#hardware-threads)
  + [1.2 Exceptions, Traps and Interrupts](#exceptions-traps-and-interrupts)
  + [1.3 Privileges](#privileges)
    - [1.3.1 Possible Combinations](#possible-combinations)
* [2 Base ISA](#base-isa)
  + [2.1 RV32I](#rv32i)
  + [2.2 RV32E](#rv32e)
  + [2.3 RV64I](#rv64i)
  + [2.4 RV128I](#rv128i)
* [3 Extensions](#extensions)
  + [3.1 Zicsr](#zicsr)
  + [3.2 RVM (Multiply-Divide Instruction Extension)](#rvm-multiply-divide-instruction-extension)
  + [3.3 RVA (Atomic Instruction Extension)](#rva-atomic-instruction-extension)
  + [3.4 RVF & RVD & RVQ (Floating Point Extensions)](#rvf-rvd-rvq-floating-point-extensions)
  + [3.5 C (Compressed Instructions Extension)](#c-compressed-instructions-extension)
* [4 Running RISC-V](#running-risc-v)
  + [4.1 Emulator, Simulators, etc](#emulator-simulators-etc)
  + [4.2 Real Hardware](#real-hardware)
* [5 See Also](#see-also)
  + [5.1 Articles](#articles)
  + [5.2 External Links](#external-links)

## Architecture

The RISC-V ISA has fixed-length 32-bit instructions aligned on their natural boundaries, but is designed to encode variable-length instructions.  
The base ISA operates on a little-endian memory system, but non-standard extensions may add support for big-endian or bi-endian.

### Hardware Threads

The RISC-V ISA specifies hardware threads, called *harts*. A *hart* is defined by its own instruction fetch unit.
A processor may contain multiple *harts*, at least one.
Each hart has an ID associated with it.

### Exceptions, Traps and Interrupts

In RISC-V the term *Exception* refers to an unusual condition at run-time associated with an instruction in the current hardware thread.  
A *Trap* is a synchronous transfer of control to a trap handler and is caused by an exceptional condition within a RISC-V thread. The trap handlers usually execute in a more privileged environment.  
An external event that occurs asynchronously to the current thread will cause an *Interrupt*. When an interrupt occurs, some instruction is selected to experience a trap.

### Privileges

The spec defines 4 privilege modes, of which a valid combination has to be implemented. The modes are:

|  |  |
| --- | --- |
| Debug | Mode for *complete* control, for debuggers |
| Machine | Mode with nearly full control, no debug registers (think firmware), not optional |
| Hypervisor | VM-Hypervisor |
| Supervisor | OS-level |
| User | Application-level, lowest privilege |

#### Possible Combinations

Valid combinations of privilege levels are:

* One level: Machine mode only for embedded systems
* Two levels: Machine and User mode, small systems
* Three levels: Machine, Supervisor and User mode, complex systems able to run Unix-like operating systems

## Base ISA

The base ISA specifies RV32I and RV64I, 32 and 64-bit respectively; most of what is said about RV32I also applies to RV64I. Additionally, there is also RV32E, a reduced version of RV32I for embedded systems, and RV128I, a 128-bit version, which is mostly a placeholder so far.

#### RV32I

RV32I offers 31 general-purpose registers (x1-x31) which hold integer values, while the x0 register is hardwired to zero; all registers are 32 bits wide. It specifies a number of logical and arithmetic operations (and, or, xor, shift left and right, addition and subtraction), all of which are available with a source register or an immediate.

#### RV32E

RV32E reduces the number of general-purpose registers to 15 (x1-x15), and x0 is still hardwired to constant zero.

#### RV64I

RV64I is very similar to its 32-bit counterpart, but offers 64-bit wide registers and can read the CSRs in one operation instead of requiring the programmer to read the upper and lower half separately. Additionally, there are some instructions to work with words (32 bit) instead of double-words.

#### RV128I

Like RV64I but with 128bit register length.

## Extensions

An extension can be one of the officially defined ones or a vendor-specific one (there is opcode space explicitly reserved for this) and can define additional elements, including opcodes and registers.

The following Standard Extensions are noteworthy here:

#### Zicsr

This extensions defines some kind of secondary address space for **Control and Status Register**, which is used for controlling
things like interrupts, privilege level, hart-local timers and such.
These registers can be accessed via the *CSR instructions*.

#### RVM (Multiply-Divide Instruction Extension)

The RVM Extension adds instructions for multiplying, dividing and computing the remainder of a division.

#### RVA (Atomic Instruction Extension)

The RVA Extension adds instruction to work atomically with memory, including reserved load and conditional store.

#### RVF & RVD & RVQ (Floating Point Extensions)

Adds additional instructions to work with floating points and also the floating point registers.
The different extensions differ in the length/precision of the floating point numbers.

#### C (Compressed Instructions Extension)

Allows 16-bit variants of common instructions with a reduced register set (16 instead of 32) and
is intended to increase code density. It can be **freely mixed** with 32-bit instructions.

## Running RISC-V

### Emulator, Simulators, etc

For advanced setups (multiple privilege modes, etc.), QEMU is probably the way to go. Other simulators [exist](https://riscv.org/software-status/#simulators),
but the author has not yet tried them :-)

### Real Hardware

Some fairly inexpensive SoCs are becoming available, notably VisionFive 2 from StartFive [[1]](https://doc-en.rvspace.org/Doc_Center/visionfive_2.html) and Star64 form Pine64 [[2]](https://wiki.pine64.org/wiki/STAR64).
Both of these are Raspberry Pi like devices based on JH7110 Quad-Core SiFive U74 64-Bit CPU with
MMU, GPU, GPIO, Ethernet, et al and run Linux.

Also note
[HiFive Unleashed](https://www.sifive.com/boards/hifive-unleashed), which is also able to run Linux, has
multiple cores, and is expandable.

The PolarFire SoC Icicle Kit [[3]](https://www.crowdsupply.com/microchip/polarfire-soc-icicle-kit) by Microchip also contains cores by SiFive and can run Linux, but is cheaper than the HiFive Unleashed.

Most other hardware implementations (which are for sale for normal consumers) are more in the
category of "microcontrollers" and lack parts like a Memory Management Unit (MMU), I/O for humans
(keyboard, graphics, sound), etc.

The Kendryte K210 (e.g. in the MAIX Bit-board) is a RV64IMACFD\_Zicsr\_Zifence processor with two harts
and quite cheap.

## See Also

### Articles

* [HiFive-1 Bare Bones](../../Misc_&_Community/Tutorials/HiFive-1_Bare_Bones.md "HiFive-1 Bare Bones")
* [RISC-V Bare Bones](../../Misc_&_Community/Tutorials/RISC-V_Bare_Bones.md "RISC-V Bare Bones")
* [RISC-V Meaty Skeleton with QEMU virt board](../../Misc_&_Community/Tutorials/RISC-V_Meaty_Skeleton_with_QEMU_virt_board.md "RISC-V Meaty Skeleton with QEMU virt board")

### External Links

* [RISC-V on Wikipedia](https://wikipedia.org/wiki/RISC-V "wikipedia:RISC-V")
* [riscv.org](https://riscv.org/)
* [RISC-V Software Listing](https://riscv.org/exchange/software/)
* [RISC-V Specifications](https://riscv.org/technical/specifications/)
* [RISC-V Assembly Programmer's Manual](https://github.com/riscv/riscv-asm-manual/blob/master/riscv-asm.md)

Retrieved from "<https://wiki.osdev.org/index.php?title=RISC-V&oldid=28383>"
