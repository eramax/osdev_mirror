---
title: "Libgcc without red zone"
date: "5 December 2023, at 12:37."
---

:   *Main article:* [Libgcc](Libgcc.md "Libgcc")

This article discuses how to build [libgcc](Libgcc.md "Libgcc") without the need to support a red-zone in your kernel.
If you're not targeting [x86-64](../Architecture/x86/X86-64.md "X86-64") you don't need this as i\*86 has no such requirements.

## Contents

* [1 What is the 'red-zone'?](Libgcc_without_red_zone.md)
* [2 Why modify libgcc?](Libgcc_without_red_zone.md)
* [3 Preparations](Libgcc_without_red_zone.md)
* [4 Building libgcc](Libgcc_without_red_zone.md)
* [5 Linking against the correct multilib version](Libgcc_without_red_zone.md)
* [6 See Also](Libgcc_without_red_zone.md)
  + [6.1 Articles](Libgcc_without_red_zone.md)

## What is the 'red-zone'?

The red-zone is a feature described in the [x86-64 ABI](System_V_ABI.md "System V ABI").

It is a 128 byte long region located directly below the stack pointer. This region is free-for-use for the compiler without the requirement to notify the application / the os or any running interrupt handler.

For user applications there is no issue as interrupts and other kernel related code won't interfere with the user stack.
In your kernel however things can get ugly, especially so if you have nested interrupts and no red-zone support.
Imagine running inside your interrupt handler, gcc puts some data inside the red zone, a nested interrupt occurs and clobbers the red-zone or vice versa.

To get around this the red-zone can be disabled by passing -mno-red-zone to [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC").

```
x86_64-elf-gcc $CFLAGS -mno-red-zone ...
```

## Why modify libgcc?

If you link against [libgcc](Libgcc.md "Libgcc") (as you should) there is one problem: [libgcc](Libgcc.md "Libgcc") is build with red-zone enabled.

So while your kernel works just fine the methods in [libgcc](Libgcc.md "Libgcc") may mess things up by accident.
The solution is simple - rebuild [libgcc](Libgcc.md "Libgcc") with -mno-red-zone. Fortunately [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") supports this in a straight forward way by providing [multilib](https://wiki.osdev.org/index.php?title=Multilib&action=edit&redlink=1 "Multilib (page does not exist)") support inside it's source tree.

## Preparations

:   *Main article:* [GCC Cross-Compiler](../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler")

Extract and prepare the [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") sources as described when building your [GCC Cross-Compiler](../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") but don't run configure just yet.

Create the following file and save it as t-x86\_64-elf inside *gcc/config/i386/* under your [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") sources.

```
# Add libgcc multilib variant without red-zone requirement

MULTILIB_OPTIONS += mno-red-zone
MULTILIB_DIRNAMES += no-red-zone
```

By default this new configuration will not be used by [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") unless it's explicitly told to.
Open gcc/config.gcc in your favorite editor and search for case block like this:

```
 x86_64-*-elf*)
 	tm_file="${tm_file} i386/unix.h i386/att.h elfos.h newlib-stdint.h i386/i386elf.h i386/x86-64.h"
 	;;
```

This is the target configuration used when creating a [GCC Cross-Compiler](../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") for x86\_64-elf.
Modify it to include the new [multilib](https://wiki.osdev.org/index.php?title=Multilib&action=edit&redlink=1 "Multilib (page does not exist)") configuration:

```
 x86_64-*-elf*)
	tmake_file="${tmake_file} i386/t-x86_64-elf" # include the new multilib configuration
	tm_file="${tm_file} i386/unix.h i386/att.h elfos.h newlib-stdint.h i386/i386elf.h i386/x86-64.h"
	;;
```

## Building libgcc

Run configure and then invoke the all-target-libgcc and install-target-libgcc as usual and [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") will build [libgcc](Libgcc.md "Libgcc") in two versions - one with red-zone enabled and one without.
You can check the successful build by checking the installed libgcc.a archives:

```
find $TOOLCHAIN_PREFIX/lib -name 'libgcc.a'
```

If all went well you should see an additional [libgcc](Libgcc.md "Libgcc") installed in the no-red-zone multilib directory:

```
./gcc/x86_64-pc-elf/4.9.1/libgcc.a
./gcc/x86_64-pc-elf/4.9.1/no-red-zone/libgcc.a
```

## Linking against the correct multilib version

Assuming you're using [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC") to link your kernel you're probably fine. All that's needed is to make sure -mno-red-zone is in your LDFLAGS when doing the final linker call.

```
x86_64-elf-gcc $LDFLAGS -mno-red-zone -o kernel $SOURCES
```

If you're unsure which [libgcc](Libgcc.md "Libgcc") version is going to be used you can check by passing -mno-red-zone and -print-libgcc-file-name to [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC"):

```
x86_64-elf-gcc -mno-red-zone -print-libgcc-file-name
lib/gcc/x86_64-pc-elf/4.9.1/no-red-zone/libgcc.a
```

## See Also

### Articles

* [GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC")
* [GCC Cross-Compiler](../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler")
* [Libgcc](Libgcc.md "Libgcc")
* [Bare Bones](../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones")

Retrieved from "<https://wiki.osdev.org/index.php?title=Libgcc_without_red_zone&oldid=28491>"
