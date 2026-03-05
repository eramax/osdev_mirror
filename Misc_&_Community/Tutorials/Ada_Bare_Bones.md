---
title: "Ada Bare Bones"
date: "12 August 2021, at 23:08."
---

*The aim of this tutorial is to produce a small Multiboot kernel written in the Ada programming language.*

## Contents

* [1 Preface](#preface)
  + [1.1 Prerequisites](#prerequisites)
    - [1.1.1 Cross-Compiler](#cross-compiler)
    - [1.1.2 GPRbuild](#gprbuild)
* [2 Ada run-time library](#ada-run-time-library)
* [3 Files](#files)
  + [3.1 gnat.adc](#gnatadc)
  + [3.2 system.ads](#systemads)
  + [3.3 Last chance handler](#last-chance-handler)
    - [3.3.1 last\_chance\_handler.ads](#last_chance_handlerads)
    - [3.3.2 last\_chance\_handler.adb](#last_chance_handleradb)
  + [3.4 Compiling the runtime](#compiling-the-runtime)
  + [3.5 startup.s](#startups)
  + [3.6 multiboot.ads](#multibootads)
  + [3.7 Console](#console)
    - [3.7.1 console.ads](#consoleads)
    - [3.7.2 console.adb](#consoleadb)
  + [3.8 bare\_bones.adb](#bare_bonesadb)
  + [3.9 linker.ld](#linkerld)
  + [3.10 makefile](#makefile)
  + [3.11 bare\_bones.gpr](#bare_bonesgpr)
* [4 Raspberry Pi](#raspberry-pi)
  + [4.1 Boot process](#boot-process)
  + [4.2 U-Boot](#u-boot)
* [5 Testing](#testing)
* [6 Source access](#source-access)
* [7 Next Steps](#next-steps)

## Preface

One of the first things people ask on the Ada IRC channel on Freenode is *"Can Ada be used for OS development?"* to which the answer is a resounding **yes**.

### Prerequisites

The following section details the prerequisite software necessary for successfully building the kernel.

#### Cross-Compiler

:   *Main article:* [GNAT Cross-Compiler](../../Development_Tools_&_Languages/Toolchain/GNAT_Cross-Compiler.md "GNAT Cross-Compiler")

This tutorial requires the use of a [cross-compiler](../../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") with Ada support targeting the i686-elf architecture. Theoretically, any Ada compiler capable of producing bare-metal ELF binaries for this architecture is suitable. The recommended compiler is [GNAT](https://www.gnu.org/software/gnat/), which is part of the GNU Compiler Collection maintained by the Free Software Foundation. Historically it was difficult to create cross-compiler builds for GNAT, but recent versions of GCC have made this much simpler. For a tutorial on how to set up a GNAT cross-compiler, refer to [this article](../../Development_Tools_&_Languages/Toolchain/GNAT_Cross-Compiler.md "GNAT Cross-Compiler").

#### GPRbuild

This tutorial will require the use of the [GPRBuild](https://docs.adacore.com/gprbuild-docs/html/gprbuild_ug.html) utility to build GNAT project files. GPRbuild is a generic build tool designed for the construction of multi-language systems. It is included with AdaCore's distribution of their proprietary GNAT compiler: [[1]](https://www.adacore.com/download) or can be built from source files obtained from AdaCore's [github profile](https://github.com/AdaCore/gprbuild). Older versions of GNAT distributed by the Free Software Foundation were able to build GNAT project files using the gnatmake utility, however newer versions do not support all the required features.

The cross-compiler mentioned above will need to be properly integrated with GPRbuild and its associated tools. This can be accomplished by following the guide detailed [here](../../Development_Tools_&_Languages/Toolchain/GNAT_Cross-Compiler.md "GNAT Cross-Compiler").

## Ada run-time library

:   *Main article:* [Ada Runtime Library](../../Hardware_&_Drivers/Timers/Ada_Runtime_Library.md "Ada Runtime Library")

The Ada run-time library is responsible for the implementation of the standard library as defined in the [Ada Language Reference Manual](http://ada-auth.org/standards/12rm/html/RM-TOC.html). Not all features outlined in the reference manual need to be implemented for every platform. Since the kernel will be running in a freestanding environment without the support of an underlying operating system, it will be built with what is known as a *a zero-footprint run-time system* (commonly abbreviated as 'ZFP'). A zero-footprint RTS will typically provide only the bare-minimum functionality for the target architecture.

The following steps will detail how to create an initial zero-footprint runtime library suitable for building the kernel.

The first step is to set up the directory structure to hold the runtime library. GNAT expects the runtime library to conform to the a set directory structure. It requires the presence of two directories: adalib and adainclude. adainclude contains the runtime package specifications and source files, which are used analogously to include files in C. adalib contains the compiled binary artifacts of the runtime library.

The following code demonstrates setting up a directory structure for the RTS:

```tcl
mkdir -p bare_bones/src/pc
cd bare_bones
mkdir -p rts/boards/i386/adalib
mkdir -p rts/boards/i386/adainclude
mkdir -p rts/src
mkdir -p obj
```

The best way to begin creating a new run-time library is to base it upon the existing source files obtained from the system GNAT installation, modifying them where necessary.

The following code demonstrates copying the required files from the host system's GNAT installation's run-time library into rts/src and then creating symbolic links to rts/boards/${arch}/adainclude. Where ${arch} is i386, armv6, etc. The source location will need to be modified to reflect the location of the system compiler.

```bash
system_compiler_dir="/usr/lib/gcc/x86_64-linux-gnu/8"
rts_dir="${PWD}/rts"

for f in "ada.ads" "a-unccon.ads" "a-uncdea.ads" "gnat.ads" "g-souinf.ads" \
"interfac.ads" "s-atacco.adb" "s-atacco.ads" "s-maccod.ads" "s-stoele.adb" \
"s-stoele.ads"
do
	cp "${system_compiler_dir}/adainclude/$f" "${rts_dir}/src/"
	ln -s "${rts_dir}/src/$f" "${rts_dir}/rts/boards/i386/adainclude/$f"
done
```markdown
## Files

### gnat.adc

During compilation the GNAT compiler will search for a file named gnat.adc within the current working directory. This file is expected to contain one or more configuration pragmas that will be applied to the current compilation. These pragma directives instruct the compiler what features of the runtime should be restricted. This is of particular importance to kernel development since many of Ada's features are not supported by a freestanding, bare-metal environment.

These pragma directives can alternatively be placed at the start of the runtime library's system.ads file (see below), however convention dictates using the gnat.adc file for this purpose.

Additionally, it is possible to apply additional global configuration files by appending the following line to the Builder package in a GNAT project file:

```ada
   package Builder is
      --  ...
      for Global_Configuration_Pragmas use "kernel.adc";
   end Builder;
```cpp
It is also possible to instruct the compiler to apply additional files containing configuration pragmas to the current compilation using the switch -gnatec=path on the command line. These configuration pragmas are applied in addition to those found in gnat.adc, if it is present.
More information on configuration files can be found in the GNAT documentation: [[2]](https://gcc.gnu.org/onlinedocs/gnat_ugn/Handling-of-Configuration-Pragmas.html)

The GNAT Reference Manual and the Ada Reference Manual provide information on the various configuration pragmas.
See below for a list of restriction pragmas useful for a bare bones kernel and runtime:

```ada
pragma Discard_Names;
pragma Restrictions (No_Enumeration_Maps);
pragma Normalize_Scalars;
pragma Restrictions (No_Exception_Propagation);
pragma Restrictions (No_Finalization);
pragma Restrictions (No_Tasking);
pragma Restrictions (No_Protected_Types);
pragma Restrictions (No_Delay);
pragma Restrictions (No_Recursion);
pragma Restrictions (No_Allocators);
pragma Restrictions (No_Dispatch);
pragma Restrictions (No_Implicit_Dynamic_Code);
pragma Restrictions (No_Secondary_Stack);
```

**Note:** *Do not use pragma No\_Run\_Time. It is obsolete.*

Below is an explanation of these configuration pragmas:

| Restriction | Purpose |
| --- | --- |
| Discard\_Names | The Ada compiler automatically generates strings containing the names of enumerated data types, among others. These strings can be used in I/O. ``` type Fruit is (Orange, Banana, Apple); --  Ada defines the following strings, "Orange", "Banana" and "Apple" in an array.  --  These strings can be accessed using the 'Image attribute, as in Put (Fruit'Image (Orange)); --  Prints "Orange" to the console. ```  This directive instructs the compiler not to generate these strings. |
| Normalize\_Scalars | Forces all scalars to be initialised. Refer to [GNAT RM:Normalize\_Scalars](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/Pragma-Normalize_005fScalars.html#Pragma-Normalize_005fScalars) for more information. |
| No\_Exception\_Propagation | This directive forces the compiler to disallow any attempt to raise an exception over a subprogram boundary. Refer to [GNAT RM:No\_Exception\_Propagation](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fException_005fPropagation.html#No_005fException_005fPropagation) for more information. Note: The [GNAT High Integrity Edition](http://docs.adacore.com/gnat-hie-docs/html/gnathie_ug_3.html#SEC8) documentation states the following:  Exception declarations and raise statements are still permitted under this restriction. A raise statement is compiled into a call of \_\_gnat\_last\_chance\_handler.  All exceptions that are not handled with an explicit exception handler within its subprogram will be caught with the Last\_Chance\_Handler subprogram. This will cause a warning to be issued at compile time. |
| No\_Exception\_Registration | Ensures no stream operations are performed on types declared in Ada.Exceptions. See [GNAT RM:No\_Exception\_Registration](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fException_005fRegistration.html#No_005fException_005fRegistration) for more information. |
| No\_Finalization | Restricts the use of controlled types. Refer to [GNAT RM:No\_Finalization](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fFinalization.html#No_005fFinalization) for more information. |
| No\_Tasking | This directive restricts all features related to tasking, including the use of protected objects. Refer to [GNAT RM:No\_Tasking](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fTasking.html#No_005fTasking) for more information. |
| No\_Protected\_Types | This reinforces the above restriction. Refer to [GNAT RM:No\_Protected\_Types](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fProtected_005fTypes.html#No_005fProtected_005fTypes) for more information. |
| No\_Delay | Restricts the use of delay statements or the calendar package. Refer to [GNAT RM:No\_Delay](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fDelay.html#No_005fDelay) for more information. |
| No\_Recursion | Restricts the use of recursion. Refer to [GNAT RM:No\_Recursion](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fRecursion.html#No_005fRecursion) for more information. |
| No\_Allocators | Restricts the use of dynamic memory. This is essential for a bare-metal application, since there is no underlying facility for allocation of dynamic memory. Refer to [GNAT RM:No\_Allocators](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fAllocators.html#No_005fAllocators) for more information. |
| No\_Dispatch | Disallows calling a subprogram using Ada's object-orientated mechanism. Refer to [GNAT RM:No\_Dispatch](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fDispatch.html#No_005fDispatch) for more information. |
| No\_Implicit\_Dynamic\_Code | Disallows nested subprograms or any other features that generate trampolines on the stack. Refer to [GNAT RM:No\_Implicit\_Dynamic\_Code](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fImplicit_005fDynamic_005fCode.html#No_005fImplicit_005fDynamic_005fCode) for more information. |
| No\_Secondary\_Stack | Ada uses a *secondary stack* to return unconstrained types, such as arbitrary length strings or variant records. This directive instructs the compiler that there is no secondary stack present, and to restrict the use of code that requires one. Refer to [GNAT RM:No\_Secondary\_Stack](http://gcc.gnu.org/onlinedocs/gcc-4.7.0/gnat_rm/No_005fSecondary_005fStack.html#No_005fSecondary_005fStack) for more information. |

Passing the -r flag to the binder instructs it to emit a list of further restrictions that are possible to apply to the project.

```ada
   package Binder is
      for Default_Switches ("Ada") use ("-r");
   end Binder;
```rust
### system.ads

Every Ada program must have access to the System package, this essentially tells the compiler what kind of hardware we are building for, therefore there will be 1 system.ads file per architecture your kernel supports.

Copy a system.ads from GCC that matches the target you are working with, in our case this is gcc-<version>/gcc/ada/system-linux-x86.ads, name it system.ads and place it into rts/boards/i386/adainclude/ we need to edit this a bit.

We don't need to change anything from the top as all the integer sizes should be correct. Go to the private part of the spec and change the following values:

1. Command\_Line\_Args => False
2. Configurable\_Run\_Time => True
3. Exit\_Status\_Supported => False
4. Stack\_Check\_Probes => False
5. Suppress\_Standard\_Library => True
6. ZCX\_By\_Default => False
7. GCC\_ZCX\_Support => False

For more information on these options, see gcc-<version>/gcc/ada/targparm.ads.

Also, add the following line in the private part of the package:

```cpp
private

   Run_Time_Name : constant String := "Bare Bones Run Time";
```sql
According to targparm.ads, it must be the first thing after the private keyword. It should also show up in error messages in parentheses, but I've not managed to get it to show up thus far. This is useful as it should show you which RTS you are currently using, just in case you configure your build incorrectly.

### Last chance handler

The Ada runtime requires the presence of a Last\_Chance\_Handler subprogram. This subprogram is used as a handler for any exceptions that are not explicitly handled within their subprogram. These calls to the Last\_Chance\_Handler procedure in the case of unhandled exceptions will be automatically generated by the compiler.

In order to facilitate this the last chance handler procedure must be defined somewhere within the program. Typically this is defined within the runtime. The last chance handler procedure may have any name, however the compiler will search for a procedure with external linkage with the name \_\_gnat\_last\_chance\_handler.

Create the following files in the rts/boards/${arch}/adainclude:

#### last\_chance\_handler.ads

```ada
with System;

procedure Last_Chance_Handler
  (Source_Location : System.Address; Line : Integer);
pragma Export (C, Last_Chance_Handler, "__gnat_last_chance_handler");
```markdown
#### last\_chance\_handler.adb

```ada
procedure Last_Chance_Handler
  (Source_Location : System.Address; Line : Integer) is
   pragma Unreferenced (Source_Location, Line);
begin
   --  TODO: Add in board-specific code to dump exception information to serial/screen.
   loop
      null;
   end loop;
end Last_Chance_Handler;
```sql
The contents of the Last\_Chance\_Handler procedure will need to be tailored to the specific platform of the kernel. Typically this procedure will dump information regarding the exception to output media such as a [serial port](../../Hardware_&_Drivers/Other_Hardware/Serial_Ports.md "Serial Ports").

### Compiling the runtime

Create a file called gnat.gpr in the root directory with the following contents:

```vhdl
library project gnat is
   type Arch_Name is ("i386", "arm");
   type Board_Name is ("pc", "rpi");

   Arch  : Arch_Name  := "i386";
   Board : Board_Name := external ("Board");

   case Board is
      when "pc" =>
         Arch := "i386";
      when "rpi" =>
         Arch  := "arm";
   end case;

   for Source_Dirs use ("rts/boards/" & Arch & "/adainclude");
   for Object_Dir use "obj"; --"rts/boards/" & Arch & "/adalib";

   package Builder is
      Basic_Switches := ("-gnat2005", "-g", "-x", "-a", "-gnatg",
			 "-gnatec=../gnat.adc");

      case Board is
         when "pc" =>
            for Default_Switches ("Ada") use Basic_Switches &
               ("-m32", "-march=i386");
         when "rpi" =>
            for Default_Switches ("Ada") use Basic_Switches &
               ("-march=armv6zk", "-mfpu=vfp", "-mfloat-abi=hard", "-marm",
                "-mcpu=arm1176jzf-s", "-mtune=arm1176jzf-s");
      end case;
   end Builder;

   package Compiler is
      for Default_Switches ("Ada") use ("-O2", "-ffunction-sections", "-fdata-sections");
   end Compiler;

   for Library_Kind use "static";
   for Library_Name use "gnat-4.6";
   for Library_Dir use "rts/boards/" & Arch & "/adalib";
end gnat;
```

Now compile with the following command:

```
gprbuild -XBoard=pc -Pgnat.gpr
```markdown
Inside rts/boards/i386/adainclude/ the RTS sources should be symbolically linked along with the custom last\_chance\_hander and system files. Inside rts/boards/i386/adalib/ there should be the libgnat-4.6.a file as well as \*.ali matching the source files, which are required by GNAT.

*Note: Please note that the above lib might need it's name changed as some OSes might have built libgnat with a version number different to the one used here. The system libnat version may be libgnat-4.4.a and GNAT will expect to find that, so change the name in the GPR file accordingly.*

### startup.s

This is the main system bootstrapping code. This version is PC specific, so place this in the src/pc directory.

*Note: This source file is written using GAS syntax.*

```bash
.global startup                         # Make the startup entry point symbol visible to the linker

# Set up the Multiboot header (see GRUB docs for details)
.set ALIGN,    1<<0                     # Align loaded modules on page boundaries
.set MEMINFO,  1<<1                     # Provide memory map
.set FLAGS,    ALIGN | MEMINFO          # This is the Multiboot 'flag' field
.set MAGIC,    0x1BADB002               # 'magic number' lets your bootloader find the header
.set CHECKSUM, -(MAGIC + FLAGS)         # Checksum required

header:                                 # Must be in the first 8kb of the kernel file
.align 4, 0x90                          # Pad the location counter (in the current subsection) to a 4-byte
                                        # storage boundary. The way alignment is specified can vary with
                                        # host system architecture.
.long MAGIC
.long FLAGS
.long CHECKSUM

# Reserve initial kernel stack space
.set STACKSIZE, 0x4000                  # 0x4000 being 16k.
.lcomm stack, STACKSIZE                 # Reserve 16k stack on a32-bit boundary
.comm  mbd, 4                           # Declare common symbol mbd, allocate it 4-bytes of
                                        # uninitialized memory.
.comm  magic, 4                         # Declare common symbol magic, allocate it 4-bytes of
                                        # uninitialized memory.

startup:
    movl  $(stack + STACKSIZE), %esp    # Set up the stack

# The following saves the contents of the registers as they will likely be
# overwritten because main is not our actual entry point, Bare_Bones is. We
# will use these 2 symbols inside Bare_Bones.

    movl  %eax, magic                   # EAX indicates to the OS that it was loaded by a Multiboot-compliant boot
                                        # loader
    movl  %ebx, mbd                     # EBX must contain the physical address of the Multiboot information
                                        # structure

    call  main                          # Call main (created by gnatbind)

    cli                                 # Disable interrupts. then intentionally hang the system.
                                        # CLI only affects the interrupt flag for the processor on which it is
                                        # executed.

hang:
    hlt                                 # Because the HLT instruction halts until an interrupt occurs, the
                                        # combination of a CLI followed by a HLT is used to intentionally hang
                                        # the computer if the kernel returns.
                                        # HLT is in a loop just in case a single HLT instruction fails to execute
                                        # for some reason, (such as in the case of an NMI).
    jmp   hang
```markdown
### multiboot.ads

I won't show the source to this package as I have made it more Ada-like and it's quite large, so I will link to the current versions, [multiboot.ads](https://github.com/Lucretia/bare_bones/blob/master/src/pc/multiboot.ads) and [multiboot.adb](https://github.com/Lucretia/bare_bones/blob/master/src/pc/multiboot.adb).

### Console

**Disclaimer:** I wrote this package a long time ago and have reformatted it using my current Ada programming style. I have not gone too far into the code, so it may not be the best implementation of an console.

The following 2 files give you access to the VGA console at 80x25 characters. As they are PC specific, they go into the src/pc directory.

#### console.ads

```ada
with System;

package Console is
   pragma Preelaborate (Console);

   type Background_Colour is
     (Black,
      Blue,
      Green,
      Cyan,
      Red,
      Magenta,
      Brown,
      Light_Grey);

   for Background_Colour use
     (Black      => 16#0#,
      Blue       => 16#1#,
      Green      => 16#2#,
      Cyan       => 16#3#,
      Red        => 16#4#,
      Magenta    => 16#5#,
      Brown      => 16#6#,
      Light_Grey => 16#7#);

   for Background_Colour'Size use 4;

   type Foreground_Colour is
     (Black,
      Blue,
      Green,
      Cyan,
      Red,
      Magenta,
      Brown,
      Light_Grey,
      Dark_Grey,
      Light_Blue,
      Light_Green,
      Light_Cyan,
      Light_Red,
      Light_Magenta,
      Yellow,
      White);

   for Foreground_Colour use
     (Black         => 16#0#,
      Blue          => 16#1#,
      Green         => 16#2#,
      Cyan          => 16#3#,
      Red           => 16#4#,
      Magenta       => 16#5#,
      Brown         => 16#6#,
      Light_Grey    => 16#7#,
      Dark_Grey     => 16#8#,
      Light_Blue    => 16#9#,
      Light_Green   => 16#A#,
      Light_Cyan    => 16#B#,
      Light_Red     => 16#C#,
      Light_Magenta => 16#D#,
      Yellow        => 16#E#,
      White         => 16#F#);

   for Foreground_Colour'Size use 4;

   type Cell_Colour is
      record
         Foreground : Foreground_Colour;
         Background : Background_Colour;
      end record;

   for Cell_Colour use
      record
         Foreground at 0 range 0 .. 3;
         Background at 0 range 4 .. 7;
      end record;

   for Cell_Colour'Size use 8;

   type Cell is
      record
         Char   : Character;
         Colour : Cell_Colour;
      end record;

   for Cell'Size use 16;

   Screen_Width  : constant Natural := 80;
   Screen_Height : constant Natural := 25;

   subtype Screen_Width_Range  is Natural range 1 .. Screen_Width;
   subtype Screen_Height_Range is Natural range 1 .. Screen_Height;

   type Row    is array (Screen_Width_Range)  of Cell;
   type Screen is array (Screen_Height_Range) of Row;

   Video_Memory : Screen;

   for Video_Memory'Address use System'To_Address (16#000B_8000#);

   pragma Import (Ada, Video_Memory);

   procedure Put
     (Char       : in Character;
      X          : in Screen_Width_Range;
      Y          : in Screen_Height_Range;
      Foreground : in Foreground_Colour := White;
      Background : in Background_Colour := Black);

   procedure Put
     (Str        : in String;
      X          : in Screen_Width_Range;
      Y          : in Screen_Height_Range;
      Foreground : in Foreground_Colour := White;
      Background : in Background_Colour := Black);

   procedure Clear (Background : in Background_Colour := Black);
end Console;
```markdown
#### console.adb

```ada
package body Console is
   procedure Put
     (Char       : in Character;
      X          : in Screen_Width_Range;
      Y          : in Screen_Height_Range;
      Foreground : in Foreground_Colour := White;
      Background : in Background_Colour := Black) is
   begin
      Video_Memory (Y)(X).Char              := Char;
      Video_Memory (Y)(X).Colour.Foreground := Foreground;
      Video_Memory (Y)(X).Colour.Background := Background;
   end Put;

   procedure Put
      (Str        : in String;
       X          : in Screen_Width_Range;
       Y          : in Screen_Height_Range;
       Foreground : in Foreground_Colour := White;
       Background : in Background_Colour := Black) is
   begin
      for Index in Str'First .. Str'Last loop
         Put (Str (Index),
              X + Screen_Width_Range (Index) - 1,
              Y,
              Foreground,
              Background);
      end loop;
   end Put;

   procedure Clear (Background : in Background_Colour := Black) is
   begin
      for X in Screen_Width_Range'First .. Screen_Width_Range'Last loop
         for Y in Screen_Height_Range'First .. Screen_Height_Range'Last loop
            Put (' ', X, Y, Background => Background);
         end loop;
      end loop;
   end Clear;
end Console;
```markdown
### bare\_bones.adb

This is platform independent and therefore goes into the src directory.

```ada
with Console; use Console;

procedure Bare_Bones is
begin
   Clear;

   Put ("Hello, bare bones in Ada.",
        Screen_Width_Range'First,
        Screen_Height_Range'First);
end Bare_Bones;
pragma No_Return (Bare_Bones);
```markdown
### linker.ld

This is a PC specific script so goes into the src/pc directory.

```cpp
OUTPUT_FORMAT(elf32-i386)

/* Tell the linker which startup code to use, we do this as there is no way to do this (well not easily) from the GNAT tools. */
STARTUP(startup.o)

ENTRY (startup)

SECTIONS
{
    . = 0x00100000;

    .text :{
        code = .; _code = .; __code = .;
        *(.text)
        *(.rodata)
    }

    .rodata ALIGN (0x1000) : {
        *(.rodata)
    }

    .data ALIGN (0x1000) : {
        data = .; _data = .; __data = .;
        *(.data)
    }

    .bss : {
        sbss = .;
        bss = .; _bss = .; __bss = .;
        *(COMMON)
        *(.bss)
        ebss = .;
    }
    end = .; _end = .; __end = .;
}
```markdown
### makefile

Place this file in the root directory.

```erlang
ARCH		=	i386
RTS_DIR		=	`pwd`/rts/boards/$(ARCH)

ifeq ($(ARCH),i386)
GPRBUILD	=	gprbuild
AS		=	as
ASFLAGS		=	--32 -march=i386

OBJS		=	obj/startup.o obj/multiboot.o obj/console.o
BOARD		=	pc

.PHONY: obj/multiboot.o obj/console.o

endif

all: bare_bones

bare_bones: $(OBJS) src/bare_bones.adb
	$(GPRBUILD) --RTS=$(RTS_DIR) -XBoard=$(BOARD) -Pbare_bones.gpr

obj/startup.o: src/$(BOARD)/startup.s
	$(AS) $(ASFLAGS) src/$(BOARD)/startup.s -o obj/startup.o

.PHONY: clean

clean:
	-rm obj/* *~ bare_bones
```markdown
### bare\_bones.gpr

Place this file in the root directory.

```go
project Bare_Bones is
   type Arch_Name is ("i386", "arm");
   type Board_Name is ("pc", "rpi");

   Arch  : Arch_Name  := "i386";
   Board : Board_Name := external ("Board");

   -- TODO: Add in a case statement that adds an arch dir to source.

   case Board is
      when "pc" =>
         for Source_Dirs use ("src", "src/pc");
      when "rpi" =>
         for Source_Dirs use ("src", "src/rpi");
   end case;

   for Object_Dir use "obj";
   for Exec_Dir use ".";
   for Main use ("bare_bones.adb");

   package Builder is
      Basic_Switches := ("-gnat2005", "-g", "-x", "-a", "-gnatg",
                         "-gnatec=../gnat.adc", "-gnaty-I", "-gnaty+d");

      case Board is
         when "pc" =>
            for Default_Switches ("Ada") use Basic_Switches &
               ("-m32", "-march=i386");
         when "rpi" =>
            for Default_Switches ("Ada") use Basic_Switches &
               ("-march=armv6zk", "-mfpu=vfp", "-mfloat-abi=hard", "-marm",
                "-mcpu=arm1176jzf-s", "-mtune=arm1176jzf-s");
      end case;
   end Builder;

   package Compiler is
      case Board is
         when "pc" =>
            for Default_Switches ("Ada") use
               ("-O0", "-g", "-ggdb", "-ffunction-sections", "-fdata-sections");
         when "rpi" =>
            for Default_Switches ("Ada") use
               ("-O0", "-g", "-ggdb", "-ffunction-sections", "-fdata-sections");

      end case;
   end Compiler;

-- To reduce size of final binary.
   package Linker is
      for Default_Switches ("Ada") use
         ("-Wl,--gc-sections", "-static", "-nostartfiles", "-nodefaultlibs",
          "-T../src/" & Board & "/linker.ld", "-v");
   end Linker;
end Bare_Bones;
```markdown
## Raspberry Pi

### Boot process

As stated in [[3]](http://www.raspberrypi.org/phpBB3/viewtopic.php?f=63&t=6685), the RPi boot proces is as follows:

1. Power on starts the stage 1 boot loader which is on the SoC, which loads the stage 2 boot loader (bootcode.bin) into L2 cache (thus turning it on).
2. bootcode.bin enables SDRAM and loads the stage 3 boot loader (loader.bin).
3. loader.bin loads and executes the VideoCore firmware (start.elf).
4. start.elf loads config.txt, cmdline.txt and kernel.img.

The config.txt file can contain aline "kernel=<name>" where you can name the kernel image anything you like.

Ideally for development we would use an emulator or some kind of netbooting facility so we don't have to keep switching the SD Card from the Pi to the PC and vice versa, this would get tedious really fast.

### U-Boot

Seems you need serial access to the board to do this, so I won't be atempting this yet.

By following the information starting on the [FreeBSD](http://kernelnomicon.org/?p=92) porting page, we can build u-boot for RPi.

```cpp
git clone git://github.com/gonzoua/u-boot-pi.git

cd u-boot-pi
make rpi_b_config
```markdown
## Testing

Make sure you have built the RTS above before this next stage otherwise you won't be able to compile the kernel.

```go
make qemu
```

On the QEMU window, it should clear the screen, the the cursor won't move so it will be in the middle of the screen, in the top-left corner will be the message "Hello, bare bones in Ada."

## Source access

I have created a Git repository on [GitHub](https://github.com/Lucretia/bare_bones) containing the source above so you don't have to do it by hand if you don't want to.

In fact there have ben a lot of changes since I started this project and it is a better idea to grab the source from GitHub as it will be more up to date. I will leave the documents above so you can see how it's evolved and also how it works, maybe a bit clearer that it is now.

## Next Steps

A useful next step for further developing the bare bones kernel outlined in this article is implementing capability for using the 'Image attributes on scalar types. This facilitates the printing of integers in string form, which is extremely useful for kernel debugging. A simple guide on how to accomplish this is detailed [here](../../Hardware_&_Drivers/Timers/Ada_Runtime_Library.md "Ada Runtime Library").

Retrieved from "<https://wiki.osdev.org/index.php?title=Ada_Bare_Bones&oldid=26305>"
