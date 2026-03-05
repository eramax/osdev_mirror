---
title: "OS Specific Toolchain"
date: "30 November 2025, at 21:46."
---

| Difficulty level |
| --- |
| [Difficulty 3.png](../../Uncategorized/Difficulty_3.png.md) Advanced |

This tutorial will guide you through creating a toolchain comprising Binutils and GCC that specifically targets your operating system. The instructions below teach Binutils and GCC how to create programs for a hypothetical OS named 'MyOS'.

Until now you have been using a [cross-compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler") configured to use an existing generic bare target. This is very convenient when starting out as you get a reliable target and the compiler doesn't make any bad assumptions because it thinks it is targeting an existing operating system. However, when you proceed it becomes useful if the compiler knows it is targeting your operating system and what its customs are. For instance, you can make the compiler define a \_\_myos\_\_ preprocessor macro, know which directories to search for include files in, what special crt\*.o files are used when linking against libc, and so on. It also becomes much easier to cross-compile software to your OS when you simply have to invoke x86\_64-myos-gcc hello.c -o hello to cross-compile a program. Additionally part of the instructions here can be applied to other software packages that also use the GNU build system, which will help you [port existing software](../../Uncategorized/Cross-Porting_Software.md "Cross-Porting Software").

This tutorial teaches you how to set up a cross-compiler that specifically targets your OS. This is actually the first step of *porting Binutils and GCC to your operating system*: Any information you give GCC about your OS will help it run on your OS. Once your OS Specific Toolchain has been set up and you have built your OS with it, you can continue by using the cross-compiler to cross-compile the compiler itself to your OS, assuming your libc and kernel is powerful enough. For more information see [Porting GCC to your OS](Porting_GCC_to_your_OS.md "Porting GCC to your OS").

## Contents

* [1 Introduction](OS_Specific_Toolchain.md)
* [2 Making your changes reproducible](OS_Specific_Toolchain.md)
* [3 Modifying Binutils](OS_Specific_Toolchain.md)
  + [3.1 config.sub](OS_Specific_Toolchain.md)
  + [3.2 bfd/config.bfd](OS_Specific_Toolchain.md)
  + [3.3 gas/configure.tgt](OS_Specific_Toolchain.md)
  + [3.4 ld/configure.tgt](OS_Specific_Toolchain.md)
  + [3.5 ld/emulparams/elf\_i386\_myos.sh](OS_Specific_Toolchain.md)
  + [3.6 ld/emulparams/elf\_x86\_64\_myos.sh](OS_Specific_Toolchain.md)
  + [3.7 ld/Makefile.am](OS_Specific_Toolchain.md)
* [4 Modifying GCC](OS_Specific_Toolchain.md)
  + [4.1 config.sub](OS_Specific_Toolchain.md)
  + [4.2 gcc/config.gcc](OS_Specific_Toolchain.md)
  + [4.3 gcc/config/myos.h](OS_Specific_Toolchain.md)
  + [4.4 libstdc++-v3/crossconfig.m4](OS_Specific_Toolchain.md)
  + [4.5 libgcc/config.host](OS_Specific_Toolchain.md)
  + [4.6 fixincludes/mkfixinc.sh](OS_Specific_Toolchain.md)
* [5 Further Customization](OS_Specific_Toolchain.md)
  + [5.1 Changing the Default Include Directory](OS_Specific_Toolchain.md)
  + [5.2 Changing the Default Library Directory](OS_Specific_Toolchain.md)
  + [5.3 Start Files Directory](OS_Specific_Toolchain.md)
  + [5.4 Dynamic linking](OS_Specific_Toolchain.md)
  + [5.5 Linker Options](OS_Specific_Toolchain.md)
* [6 Selecting a C Library](OS_Specific_Toolchain.md)
* [7 Building](OS_Specific_Toolchain.md)
* [8 Conclusion](OS_Specific_Toolchain.md)
* [9 Common errors](OS_Specific_Toolchain.md)
  + [9.1 Whitespaces](OS_Specific_Toolchain.md)
  + [9.2 Autoconf](OS_Specific_Toolchain.md)
* [10 See Also](OS_Specific_Toolchain.md)
  + [10.1 Articles](OS_Specific_Toolchain.md)

## Introduction

You need the following before you get started:

* A build environment that can successfully build a [GCC Cross-Compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler").
* autoconf (exactly version 2.69)
* automake (exactly version 1.15.1)
* libtool
* The latest Binutils source code (2.39 at time of writing).
* The latest GCC source code (12.2.0 at time of writing).
* Knowledge of the internals of Binutils and GCC.
* Knowledge of autoconf and automake.
* The dependencies of Binutils and GCC as detailed in [GCC Cross-Compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler").

If you're compiling a later version of GCC/binutils, find versions of autoconf and automake that were released just prior to your version of GCC/binutils. See the [Cross-Compiler Successful Builds](Cross-Compiler_Successful_Builds.md "Cross-Compiler Successful Builds") page for known compatible versions of GCC and binutils.

Additionally you will need a [C Library](../Languages/C_Library.md "C Library") as described in a later section. As detailed in [Hosted GCC Cross-Compiler](Hosted_GCC_Cross-Compiler.md "Hosted GCC Cross-Compiler"), it doesn't need to support much and the functionality can be stubbed, but libgcc will need to believe you have a libc.

You should decide exactly what targets you'll add to Binutils and GCC. If you have been using a generic i686-elf or x86\_64-elf or such target, you'll simply want to swap -elf with -myos and get i686-myos and x86\_64-myos. Naturally, don't actually write myos, but rather use the name of your OS converted to lower case. See [Target Triplet](../../Uncategorized/Target_Triplet.md "Target Triplet").

This tutorial currently only have instructions for adding a new x86 and x86\_64 target for myos, but it serves as a good enough example that it should be trivial to add more processors by basing it on these instructions and what other operating systems have done.

## Making your changes reproducible

Since at some point you might have a contributor that wants participate in your project, you likely want to make your toolchain setup reproducible. Instead of downloading the tar-balls, it is therefore a good idea to clone the repositories of binutils (<https://sourceware.org/git/binutils-gdb.git>) and gcc (<https://gcc.gnu.org/git/gcc.git>) locally.

All release versions are tagged within these repositories, so you can use "git checkout binutils-2\_39" and "git checkout releases/gcc-12.2.0" to switch to the correct versions respectively. After making the described changes, you can easily create a patch using "git diff" which you can reuse later.
Another option would be to fork one of the mirror repositories on GitHub.

## Modifying Binutils

### config.sub

This is a file you will modify in the same way for each package. It is a GNU standard file produced by including the line 'AC\_CANONICAL\_SYSTEM' in a configure.ac that is processed by autoconf, and is designed to convert a canonical name of the form i686-pc-myos into separate variables for the processor, vendor and OS, and also rejects systems it doesn't know about. We simply need to add 'myos' to the list of acceptable operating systems. Find the section that begins with the comment "Now accept the basic system types" (it begins '-gnu\*') and add '-myos\*' to the list. Find a line with some free room and add your entry there.

### bfd/config.bfd

This file is part of the configuration for libbfd, the back-end to Binutils which provides a consistent interface for many object file formats. Generally, each platform-specific version of Binutils contains a libbfd which only supports the object files normally in use on that system, as otherwise the library would be massive (libbfd can support a \_lot\_ of object types). We need to associate our os with some particular object types. There is a long list starting 'WHEN ADDING ENTRIES TO THIS MATRIX' with the first line as 'case "${targ}" in'. We need to add our full canonical name to this list, by adding some cases such as:

```
  i[3-7]86-*-myos*)
    targ_defvec=i386_elf32_vec
    targ_selvecs=
    targ64_selvecs=x86_64_elf64_vec
    ;;
#ifdef BFD64
  x86_64-*-myos*)
    targ_defvec=x86_64_elf64_vec
    targ_selvecs=i386_elf32_vec
    want64=true
    ;;
#endif
```

**Note:** If using binutils-2.24 or older, change *i386\_elf32\_vec* to *bfd\_elf32\_i386\_vec* and *x86\_64\_elf64\_vec* to *bfd\_elf64\_x86\_64\_vec*.

Be sure to follow the instructions in the comment block above the list and add your entry beneath the comment "#START OF targmatch.h". If you like, you could support different object formats (look at other entries in the list, and the contents of 'bfd' for hints) and also provide more than one to the targ\_selvecs line. For instance, you can support coff object files if you add i386coff\_vec to the targ\_selvecs list. All the x86\_64 entries in the file file are wrapped in #ifdef BFD64, as when targmatch.sed processes this file to turn it into to targmatch.h, it will add #ifdef BFD64 so that the relevant code is only compiled when targeting a 64 bit platform

### gas/configure.tgt

This file tells the gnu assembler what type of output to generate for each target. It automatically matches the i686 part of your target and generates the correct output for that. We just need to tell it what type of object file to generate for myos. In the section starting 'Assign object format ... case ${generic\_target} in' you need to add a line like

```
  i386-*-myos*)    fmt=elf ;;
```

You should use 'i386' in this line even if you are targeting x86\_64. This is the only file where you should do it. It is basically because the variable 'generic\_target' is not your canonical target name, but rather a variable generated further up in the configure.tgt file, and it sets the first part to i386 for any i[3-7]86 or x86\_64.

Note: this will use the 'generic' emulation. One side-effect is that gas will interpret slash ('/') as a comment, not as a division operator. This will break any code like "movl $(ADDRESS/PAGE\_SIZE), %eax". Using "fmt=elf em=gnu ;;" or "fmt=elf em=linux ;;" will disable slash as a comment character.

### ld/configure.tgt

This file tells the gnu linker what 'emulation' to use for each target. An emulation is basically a combination of linker script and executable file format. We are going to define our own emulation called elf\_i386\_myos. We need to add an entry to the case statement here after 'Please try to keep this table more or less in alphabetic order ... case "${targ}" in':

```
i[3-7]86-*-myos*)
			targ_emul=elf_i386_myos
			targ_extra_emuls=elf_i386
			targ64_extra_emuls="elf_x86_64_myos elf_x86_64"
			;;
x86_64-*-myos*)
			targ_emul=elf_x86_64_myos
			targ_extra_emuls="elf_i386_myos elf_x86_64 elf_i386"
			;;
```

* **elf\_i386\_myos** is a 32-bit target for your OS.
* **elf\_x86\_64\_myos** is a 64-bit target for your OS.
* **elf\_i386** is a bare 32-bit target as you had with i686-elf.
* **elf\_x86\_64** is a bare 64-bit target for your OS as you had with x86\_64-elf.

This setup provides you with a 32-bit toolchain that also can produce 64-bit executables, and a 64-bit toolchain that can also produce 64-bit executables. This comes in handy if you use objcopy, for instance. You can also add targ\_extra\_emuls entries to specify other targets ld should support. See the ld/configure.tgt file for examples.

### ld/emulparams/elf\_i386\_myos.sh

Now we need to actually define our emulation. There is a generic file called ld/genscripts.sh which creates the required linker scripts for our target (you need more than one, depending on shared object usage and the like: I have 13 for a single target). It uses a linker script template (from the ld/scripttempl directory) to do this, and it creates the actual emulation C file from an emulation template (from the ld/emultempl directory). These templates are customised by running a script in the ld/emulparams directory which sets various variables. You are welcome to define your own emulation and linker templates, but I find the ELF ones adequate, given that they can be customised by simply adding a file to the emulparams directory. This is what we are going to do now. The content of the file could be something like:

```
source_sh ${srcdir}/emulparams/elf_i386.sh
TEXT_START_ADDR=0x08000000
```

This script is included by ld/genscripts.sh to customize its behavior through shell variables. We include the base elf\_i386.sh script as it sets reasonable defaults. Finally, we override the variables whose defaults we disagree with.

There are a large number of variables that can be set here to customize your toolchain. Read the documentation and look at existing emulations for further information. These are some of the variables that can be set:

* **GENERATE\_SHLIB\_SCRIPT**=*yes|no* Whether to generate a linker script for shared libraries. We enable this as you might want it later.
* **GENERATE\_PIE\_SCRIPT**=*yes|no* Whether to generate a linker script for position independent executables. We enable this as you might want it later.
* **SCRIPT\_NAME**=*name* Controls which ld/scripttempl/*name*.sc script generates our linker scripts.
* **TEMPLATE\_NAME**=*name* Controls which ld/emultempl/*name*.em script generates our bfd emulation C implementation.
* **OUTPUT\_FORMAT**=*name* The name of the BFD output target we use.
* **TEXT\_START\_ADDR**=0x*value* Controls where the executable begins in memory.

You can read the base elf\_i386.sh script for the defaults of these variables, you can then decide for yourself if you wish to override them for your operating system.

### ld/emulparams/elf\_x86\_64\_myos.sh

This file is just like the above ld/emulparams/elf\_i386\_myos.sh but for x86\_64.

```
source_sh ${srcdir}/emulparams/elf_x86_64.sh
```

### ld/Makefile.am

We now just need to tell make how to produce the emulation C file for our specific emulation. Putting the 'targ\_emul=elf\_i386\_myos' line into ld/configure.tgt above implies that your host linker will try to link your target ld executable with an object file called eelf\_i386\_myos.o. There is a default rule to generate this from eelf\_i386\_myos.c, so we just need to tell it how to make this eelf\_i386\_myos.c file. As stated above, we let the genscripts.sh file do the hard work. You need to add eelf\_i386\_myos.c to the ALL\_EMULATION\_SOURCES list; you also need to add eelf\_x86\_64\_myos.c to the ALL\_64\_EMULATION\_SOURCES list if applicable.

**Note**: You *must* run automake in the ld directory after you modify Makefile.am to regenerate Makefile.in.

## Modifying GCC

### config.sub

Similar modification to config.sub in Binutils.

### gcc/config.gcc

This file defines what needs to be built for each particular target and what to include in the final executable. There are two main sections: one which defines generic options for your operating system, and those which define options specific to your operating system on each individual machine type.

For the first part, find the 'case ${target} in' line just after '# Common parts for widely ported systems' (around line 688) and add something like:

```
*-*-myos*)
  extra_options="$extra_options gnu-user.opt"
  gas=yes
  gnu_ld=yes
  default_use_cxa_atexit=yes
  use_gcc_stdint=provide
  ;;
```

* **extra\_options="$extra\_options gnu-user.opt"** our operating system has options such as -pthread
* **gas=yes** our operating system by default uses the GNU assembler
* **gnu\_ld=yes** out operating system by default uses the GNU linker
* **default\_use\_cxa\_atexit=yes** We will provide *\_\_cxa\_atexit* (You will need to provide this in your standard library)
* **use\_gcc\_stdint=provide** This instructs gcc to provide you with a *stdint.h* appropiate for your target. Change provide to wrap if you have your own *stdint.h*, to make GCC wrap yours. Alternatively use none to make gcc not install such a header and let libc supply it.

The second section we need to add to is the architecture-specific one. Find the 'case ${target} in' line just before 'tm\_file="${tm\_file} elfos.h newlib-stdint.h"' (around line 1094) and add something like:

```
i[34567]86-*-myos*)
    tm_file="${tm_file} i386/unix.h i386/att.h elfos.h glibc-stdint.h i386/i386elf.h myos.h gnu-user.h"
    ;;
x86_64-*-myos*)
    tm_file="${tm_file} i386/unix.h i386/att.h elfos.h glibc-stdint.h i386/i386elf.h i386/x86-64.h myos.h gnu-user.h"
    ;;
```

This defines which target configuration header files gets used. You can make i386/myos32.h and i386/myos64.h files if desired.

### gcc/config/myos.h

This header allows you to customize your toolchain using preprocessor macros. The relevant parts of GCC will include this header (as controlled by gcc/config.gcc) and modify the behavior according to your customizations.

You can explore gcc/defaults.h for a full list of things you can modify, and more importantly, the assumptions GCC will make about various aspects of your target. For instance, if PID\_TYPE is not defined in myos.h, then GCC will default it to int, which can be problematic if that's not what your pid\_t is defined as.

```
/* Useful if you wish to make target-specific GCC changes. */
#undef TARGET_MYOS
#define TARGET_MYOS 1

/* Default arguments you want when running your
   i686-myos-gcc/x86_64-myos-gcc toolchain */
#undef LIB_SPEC
#define LIB_SPEC "-lc" /* link against C standard library */

/* Files that are linked before user code.
   The %s tells GCC to look for these files in the library directory. */
#undef STARTFILE_SPEC
#define STARTFILE_SPEC "crt0.o%s crti.o%s crtbegin.o%s"

/* Files that are linked after user code. */
#undef ENDFILE_SPEC
#define ENDFILE_SPEC "crtend.o%s crtn.o%s"

/* Additional predefined macros. */
#undef TARGET_OS_CPP_BUILTINS
#define TARGET_OS_CPP_BUILTINS()      \
  do {                                \
    builtin_define ("__myos__");      \
    builtin_define ("__unix__");      \
    builtin_assert ("system=myos");   \
    builtin_assert ("system=unix");   \
    builtin_assert ("system=posix");   \
  } while(0);
```

### libstdc++-v3/crossconfig.m4

This file describes how the libstdc++ configure file will examine your operating system and adjust the provided features of libstdc++ accordingly. Add a case similar to

```
  *-myos*)
    GLIBCXX_CHECK_COMPILER_FEATURES
    GLIBCXX_CHECK_LINKER_FEATURES
    GLIBCXX_CHECK_MATH_SUPPORT
    GLIBCXX_CHECK_STDLIB_SUPPORT
    ;;
```

**Note**: You need to run autoconf in the libstdc++-v3 directory.

### libgcc/config.host

Find the 'case ${host} in' just prior to 'extra\_parts="$extra\_parts crtbegin.o crtend.o crti.o crtn.o"' (around line 368) and add the cases:

```
i[34567]86-*-myos*)
	extra_parts="$extra_parts crti.o crtbegin.o crtend.o crtn.o"
	tmake_file="$tmake_file i386/t-crtstuff t-crtstuff-pic t-libgcc-pic"
	;;
x86_64-*-myos*)
	extra_parts="$extra_parts crti.o crtbegin.o crtend.o crtn.o"
	tmake_file="$tmake_file i386/t-crtstuff t-crtstuff-pic t-libgcc-pic"
	;;
```

### fixincludes/mkfixinc.sh

You should disable fixincludes for your operating system. Find the case statement and add a pattern for your operating system. For instance:

```
# Check for special fix rules for particular targets
case $machine in
    *-myos* | \
    *-*-myos* | \
    i?86-*-cygwin* | \
	# (... snip ...)
    powerpcle-*-eabi* )
	#  IF there is no include fixing,
	#  THEN create a no-op fixer and exit
	(echo "#! /bin/sh" ; echo "exit 0" ) > ${target}
        ;;
```

A number of operating systems (especially older and obscure ones) provide troublesome systems headers that fail to strictly comply with various standards. The GCC developers consider it their job to fix these headers. GCC will look into your system root, apply a bunch of patterns to detect headers it doesn't like, then it copies that header into a private GCC system directory (that overrides your standard system directory) and attempts to fix the header. Sometimes fixincludes even break working headers (some people refer to it as breakincludes).

This is rather inconvenient as your libc will likely happen to trigger these patterns (and false positives often happens). Any time you change your system headers, you have to rebuild your compiler so the fixed versions get updated. The first time you encounter this, it will show up as a system header that does nothing different even though you edit it.

This addition to the mkfixinc.sh file forcefully disables fixincludes for your operating system. It's your job to provide working system headers, not the compiler developers'.

## Further Customization

**TODO**: Document more various tips and tricks for further customization of OS specific toolchains.

### Changing the Default Include Directory

If you wish to change the default include directory from /usr/include, you can override the native\_system\_header\_dir variable in gcc/config.gcc in the case for your OS.

### Changing the Default Library Directory

If you wish to change the default library directory from /usr/lib, you can change it to /lib by adding the following block of code to the case just below the declaration of NATIVE\_LIB\_DIRS in binutils/ld/configure.tgt (around line 1056).

```
*-*-myos*)
  NATIVE_LIB_DIRS='/lib /local/lib'
  ;;
```

### Start Files Directory

You can modify which directory GCC looks for the crt0.o, crti.o and crtn.o in. The path to that directory is stored in STANDARD\_STARTFILE\_PREFIX. For instance, if you change the library directory to /lib in Binutils and want GCC to match, you can add the following to gcc/config/myos.h:

```
#undef STANDARD_STARTFILE_PREFIX
#define STANDARD_STARTFILE_PREFIX "/lib/"
```

Note that the trailing slash is important as the raw crt\*.o names are appended without first adding a slash.

### Dynamic linking

If you want to support dynamic linking with your toolchain, you need to...

* Pass the "--enable-shared" flag to the ./configure scripts of both binutils and gcc
* Set LINK\_SPEC in your "gcc/config/myos.h" so the gcc driver will pass the correct flags to the linker:

```
#undef LINK_SPEC
#define LINK_SPEC "%{shared:-shared} %{static:-static} %{!shared: %{!static: %{rdynamic:-export-dynamic}}}"
```

### Linker Options

You can modify the arguments passed to the linker using LINK\_SPEC. This can be used to force 4KB alignment of sections on 64 bit systems, as ld defaults to 2MB alignment.

```
/* Tell ld to force 4KB pages*/
#undef LINK_SPEC
#define LINK_SPEC "-z max-page-size=4096"
```

## Selecting a C Library

:   *Main article:* [C Library](../Languages/C_Library.md "C Library")

At this point, you have to decide which [C Library](../Languages/C_Library.md "C Library") to use. You have options:

* [Create your own C library](../Languages/Creating_a_C_Library.md "Creating a C Library").
* Pick an existing [C Library](../Languages/C_Library.md "C Library") such as [Newlib](../../Uncategorized/Porting_Newlib.md "Porting Newlib").

## Building

:   *Main article:* [Hosted GCC Cross-Compiler](Hosted_GCC_Cross-Compiler.md "Hosted GCC Cross-Compiler")

Your OS specific toolchain is built differently from the introductory i686-elf toolchain as it has a user-space and standard library. In particular, you need to ensure your libc meets the minimum requirements for libgcc. You need to install the standard library headers into your [System Root](../../Misc_&_Community/Tutorials/Meaty_Skeleton.md "Meaty Skeleton") before building the cross-compiler. You need to tell the cross-binutils and cross-gcc where the system root is via the configure option --with-sysroot=/path/to/sysroot. You can then build your libc with your cross-compiler and then finally libstdc++ if desired.

## Conclusion

You now have a i686-myos toolchain that can be used instead of your old i686-elf toolchain. Your new toolchain is effectively just a renamed i686-elf with customizations. You should switch all your operating system build scripts to use this new compiler, even the kernel and libk, as your new compiler is capable of providing a freestanding environment.

You will certainly wish to package up your custom toolchain (and be able to create a diff between the upstream version and your custom version for others to audit). Contributors should be able to download tarballs of your myos-binutils and myos-gcc packages, so they can build themselves your custom toolchain.

## Common errors

### Whitespaces

Some files need tabs, some files need spaces and some files accept happily any mixture. Use an editor that can display special chars such as tabs and spaces, to be sure you use the right form. Whitespace errors may result in 'make' reporting missing separators. Some editors will replace a tab with four spaces, which will also cause invalid separator issues.

### Autoconf

There are several steps that conclude in running 'autoconf' or 'automake', 'autoreconf', be sure you did not miss them. The order of autoconf/-reconf calls in a package is important. These errors may result in missing subdirectories of the build-\* directory and/or 'make' reporting missing targets.

## See Also

### Articles

* [GCC](GCC.md "GCC")

Retrieved from "<https://wiki.osdev.org/index.php?title=OS_Specific_Toolchain&oldid=29775>"
