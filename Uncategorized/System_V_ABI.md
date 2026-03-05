---
title: "System V ABI"
date: "20 October 2025, at 19:38."
---

The **System V Application Binary Interface** is a set of specifications that detail [calling conventions](Calling_Conventions.md "Calling Conventions"), [object file formats](Object_Files.md "Object Files"), [executable file formats](../Development_Tools_&_Languages/Formats/Executable_Formats.md "Executable Formats"), dynamic linking semantics, and much more for systems that complies with the *X/Open Common Application Environment Specification* and the *System V Interface Definition*. It is today the standard ABI used by the major Unix operating systems such as Linux, the BSD systems, and many others. The [Executable and Linkable Format](../Development_Tools_&_Languages/Formats/Executable_and_Linkable_Format.md "Executable and Linkable Format") (ELF) is part of the System V ABI.

The ABI is organized as a portable base document and platform-specific supplements that fill in the blank gaps. Unofficial new architecture processor supplements have been published as the format has been adapted to new platforms such as [X86-64](../Architecture/x86/X86-64.md "X86-64"). The standard is extensible and the format continues to evolve as Unix vendors add new features. Due to the many unofficial supplement specifications and the chaotic history of the Unix operating systems, the current situation is that the System V ABI has become a family of unofficial draft specifications with no real central governing body.

Many of the advanced feature such as dynamic linking are optional and loading a simple statically linked [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") program is straightforward. Earlier versions of the standard were more ambitious and attempted to standardize software package installation formats and X11 details, while these obsolete details are disregarded today. The ABI is well-understood by common operating system development tools like [Binutils](../Development_Tools_&_Languages/Toolchain/Binutils.md "Binutils") and [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC"). Toolchains such as i686-elf-gcc generate code and executable files according to this ABI.

## Contents

* [1 Executable and Linkable Format](System_V_ABI.md)
* [2 Calling Convention](System_V_ABI.md)
  + [2.1 i386](System_V_ABI.md)
  + [2.2 x86-64](System_V_ABI.md)
* [3 See Also](System_V_ABI.md)
  + [3.1 Documents](System_V_ABI.md)
  + [3.2 External Links](System_V_ABI.md)

## Executable and Linkable Format

:   *Main article:* [Executable and Linkable Format](../Development_Tools_&_Languages/Formats/Executable_and_Linkable_Format.md "Executable and Linkable Format")

The [Executable and Linkable Format](../Development_Tools_&_Languages/Formats/Executable_and_Linkable_Format.md "Executable and Linkable Format") is standardized as an adaptable file format in the System V ABI. Each processor supplement subtly changes the file format by declaring the size of abstract types used in the ELF format structures as well as the endianness. This allows the skeleton file format to be adapted to multiple processor architectures, where the difference between 32-bit and 64-bit systems are handled by simply increasing the size of various header fields. The format is powerful enough to contain auxiliary information such as debugging information, relocations for dynamic libraries and other vendor-specific miscellaneous information. This allows using the same format for both object files and linked executables.

## Calling Convention

This is a short overview of the important [calling convention](Calling_Conventions.md "Calling Conventions") details for the major System V ABI architectures. This is an incomplete account and you should consult the relevant processor supplement document for the details. Additionally, you can use the -S compiler option to stop the compilation process before the assembler is invoked, which lets you study how the compiler translates code to assembly following the relevant calling convention.

### i386

This is a 32-bit platform. The stack grows downwards. Parameters to functions are passed on the stack in reverse order such that the first parameter is the last value pushed to the stack, which will then be the lowest value on the stack. Parameters passed on the stack may be modified by the called function. Functions are called using the call instruction that pushes the address of the next instruction to the stack and jumps to the operand. Functions return to the caller using the ret instruction that pops a value from the stack and jump to it. The stack is 4-byte aligned all the time, on older systems and those honouring the SYSV psABI. On some newer systems, the stack is additionally 16-byte aligned just before the call instruction is called (usually those that want to support SSE instructions); consult your manual (GNU/Linux on i386 has recently become such a system, but code mixing with 4-byte stack alignment-assuming code is possible).

Functions preserve the registers ebx, esi, edi, ebp, and esp; while eax, ecx, edx are scratch registers. The return value is stored in the eax register, or if it is a 64-bit value, then the higher 32-bits go in edx. Functions push ebp such that the caller-return-eip is 4 bytes above it, and set ebp to the address of the saved ebp. This allows iterating through the existing stack frames. This can be eliminated by specifying the -fomit-frame-pointer GCC option.

As a special exception, GCC assumes the stack is not properly aligned and realigns it when entering main or if the attribute ((force\_align\_arg\_pointer)) is set on the function.

The direction flag **must be clear** before calling a function and is expected clear on exit too. This allows more efficient forward byte string operations. [1] [2] **The System V ABI has the same requirement for 64-bit.**

[1]: https://www.sco.com/developers/devspecs/abi386-4.pdf (page 38)

[2]: https://learn.microsoft.com/en-us/cpp/c-runtime-library/direction-flag?view=msvc-170

### x86-64

This is a 64-bit platform. The stack grows downwards. Parameters to functions are passed in via the registers rdi, rsi, rdx, rcx, r8, and r9. Floating-point parameters are passed in via xmm0 through xmm7. Unlike the standard parameter passing registers, floating point registers are not preserved between function calls. Any additional arguments that do not fit in these registers are passed on the stack in reverse order. Parameters passed via the stack may be modified by the called function. Functions are called using the call instruction, which pushes the address of the next instruction onto the stack and jumps to the operand. Functions return to the caller using the ret instruction, which pops the return address from the stack and jumps to it. The stack is 16-byte aligned just before the call instruction is executed.

Functions preserve the registers rbx, rsp, rbp, r12, r13, r14, and r15; while rax, rdi, rsi, rdx, rcx, r8, r9, r10, r11 are scratch registers. The return value is stored in the rax register, or if it is a 128-bit value, then the higher 64-bits go in rdx. Optionally, functions push rbp such that the caller-return-rip is 8 bytes above it, and set rbp to the address of the saved rbp. This allows iterating through the existing stack frames. This can be eliminated by specifying the -fomit-frame-pointer GCC option.

If the return value does not fit in rax and rdx, then the caller must reserve storage space and pass a pointer in rdi as-if it was the first argument. The callee must return the same pointer in rax.

Signal handlers are executed on the same stack, but 128 bytes known as the red zone is subtracted from the stack before anything is pushed to the stack. This allows small leaf functions to use 128 bytes of stack space without reserving stack space by subtracting from the stack pointer. The red zone is well-known to cause problems for x86-64 kernel developers, as the CPU itself doesn't respect the red zone when calling interrupt handlers. This leads to a subtle kernel breakage as the ABI contradicts the CPU behavior. The solution is to build all kernel code with -mno-red-zone or by handling interrupts in kernel mode on another stack than the current (and thus implementing the ABI).

## See Also

### Documents

**TODO:** *Ensure whether these are the latest official links. These documents are simply what I could find through a quick online search.*

* base document and addons
  + [System V ABI - Latest Base Document](http://www.sco.com/developers/gabi/latest/contents.html)
  + [System V ABI - Older Base Document](http://www.sco.com/developers/devspecs/gabi41.pdf)
  + [ELF Handling For Thread-Local Storage](http://www.akkadia.org/drepper/tls.pdf)
* x86 (i8086, i386, amd64, x32, k1om)
  + [System V ABI - AMD64 Architecture Processor Supplement](https://gitlab.com/x86-psABIs/x86-64-ABI)
  + [System V ABI - Intel386 Architecture Processor Supplement](http://www.sco.com/developers/devspecs/abi386-4.pdf)
  + [System V ABI - K1OM Architecture Processor Supplement](http://software.intel.com/sites/default/files/forum/278102/k1om-psabi-1.0.pdf)
* MIPS
  + [System V ABI - MIPS RISC Processor Supplement](http://math-atlas.sourceforge.net/devel/assembly/mipsabi32.pdf)
  + [System V ABI - MIPSpro™ 64-Bit](http://math-atlas.sourceforge.net/devel/assembly/mipsabi64.pdf)
  + [System V ABI - MIPSpro™ N32 ABI Handbook](http://math-atlas.sourceforge.net/devel/assembly/007-2816-005.pdf)
* PowerPC
  + [System V ABI - PowerPC Processor Supplement](http://math-atlas.sourceforge.net/devel/assembly/elfspec_ppc.pdf)
  + [System V ABI - 64-bit PowerPC](http://math-atlas.sourceforge.net/devel/assembly/PPC-elf64abi-1.7.pdf)
* SPARC
  + [System V ABI - SPARC® Processor Supplement](http://math-atlas.sourceforge.net/devel/assembly/abi_sysV_sparc.pdf)
  + [System V ABI - SPARC® Version 9 Processor Supplement](http://math-atlas.sourceforge.net/devel/assembly/64.psabi.1.33.ps.Z)
* Itanium
  + [System V ABI - IA-64 Architecture Processor Supplement](http://www.csee.umbc.edu/portal/help/architecture/24537001.pdf)
* ⚠ not SYSV ABI, but at least the architecture-official calling standards:
  + [DEC Alpha calling standard](http://bitsavers.trailing-edge.com/pdf/dec/alpha/Alpha_Calling_Standard_Rev_2.0_19900427.pdf)

### External Links

* [System V ABI Website](http://www.sco.com/developers/gabi/)
* [Linux Foundation — Referenced Specifications](https://refspecs.linuxfoundation.org/)
* [Introduction to Computer Architecture — Technical Documents](https://course.ece.cmu.edu/~ece447/s15/doku.php?id=techdocs)

Retrieved from "<https://wiki.osdev.org/index.php?title=System_V_ABI&oldid=29723>"
