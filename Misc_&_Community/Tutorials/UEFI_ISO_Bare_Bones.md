---
title: "UEFI App Bare Bones"
date: "12 July 2022, at 18:31."
---

|  |
| --- |
| **WAIT! Have you read [Getting Started](Getting_Started.md "Getting Started"), [Beginner Mistakes](../../Uncategorized/Beginner_Mistakes.md "Beginner Mistakes"), and some of the related [OS theory](../../Uncategorized/OS_theory_1.md "Category:OS theory")?** |

| Difficulty level |
| --- |
| ![Difficulty 2.png](../../assets/images/Difficulty_2.png) Medium |

In this tutorial, developers will create a hard drive or ISO image containing a bare bones UEFI application for the x86-64 platform.

It is recommended to have read and fully understood the [Bare Bones](Bare_Bones.md "Bare Bones") tutorial first. The [UEFI](../../Booting_&_Firmware/Firmware/UEFI.md "UEFI") page provides some background to the UEFI boot process and should also be consulted first.

This tutorial uses the header files and GUID definitions from the [GNU-EFI](../../Uncategorized/GNU-EFI.md "GNU-EFI") project, but does **not** use the gnu-efi build system, but rather the MinGW-w64 or LLVM/Clang toolchain.

## Contents

* [1 Prerequisites](#prerequisites)
* [2 Testing the emulator](#testing-the-emulator)
* [3 Preparing the files](#preparing-the-files)
  + [3.1 hello.c](#helloc)
  + [3.2 gnu-efi/lib/data.c](#gnu-efilibdatac)
  + [3.3 gnu-efi/lib/lib.h](#gnu-efiliblibh)
* [4 Building](#building)
  + [4.1 Under LLVM/clang](#under-llvmclang)
* [5 Creating the FAT image](#creating-the-fat-image)
  + [5.1 Running as a USB stick image](#running-as-a-usb-stick-image)
  + [5.2 Creating and running the HD image](#creating-and-running-the-hd-image)
  + [5.3 Creating and running the CD image](#creating-and-running-the-cd-image)
* [6 What to do next?](#what-to-do-next)
* [7 Common problems](#common-problems)
* [8 See also](#see-also)

## Prerequisites

Developers will need a [GCC Cross-Compiler](../../Development_Tools_&_Languages/Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler") or Clang targeting the **x86\_64-w64-mingw32** target (for [PE](../../Development_Tools_&_Languages/Formats/PE.md "PE") output), and the [**gnu-efi**](https://sourceforge.net/projects/gnu-efi/) package (for UEFI headers). Most Linux distros provide cross-compilers for this target, so it's usually not necessary to build it yourself. This example does not link against [GNU-EFI](../../Uncategorized/GNU-EFI.md "GNU-EFI") or follow its build process; only the headers are used.

To build the EFI filesystem image, developers can use [MTools](../../Uncategorized/MTools.md "MTools") or [**mkgpt**](https://github.com/jncronin/mkgpt) to create a hard disk image. To build a CD image, **xorriso** (in [mkisofs](../../Uncategorized/Mkisofs.md "Mkisofs") emulation mode) will be needed. To run under an emulator, it is best to use **qemu-system-x86\_64** coupled with the [**x64 OVMF firmware**](http://tianocore.sourceforge.net/wiki/OVMF).

Under an apt-based system (e.g. Debian/Ubuntu), developers can run:

```
sudo apt-get install qemu ovmf gnu-efi binutils-mingw-w64 gcc-mingw-w64 xorriso mtools
```

To install mkgpt you can run these commands:

```cpp
git clone https://github.com/jncronin/mkgpt.git
cd mkgpt
automake --add-missing
autoreconf
./configure
make
sudo make install
```markdown
## Testing the emulator

Now is a good time to check the emulator is working successfully with the OVMF firmware.

```
qemu-system-x86_64 -L OVMF_dir/ -pflash OVMF.fd
```markdown
should launch qemu and launch a UEFI shell prompt.

## Preparing the files

### hello.c

Next, create a file with the following:

```cpp
#include <efi.h>
#include <efilib.h>

EFI_STATUS efi_main(EFI_HANDLE ImageHandle, EFI_SYSTEM_TABLE *SystemTable)
{
    EFI_STATUS Status;
    EFI_INPUT_KEY Key;

    /* Store the system table for future use in other functions */
    ST = SystemTable;

    /* Say hi */
    Status = ST->ConOut->OutputString(ST->ConOut, L"Hello World\r\n"); // EFI Applications use Unicode and CRLF, a la Windows
    if (EFI_ERROR(Status))
        return Status;

    /* Now wait for a keystroke before continuing, otherwise your
       message will flash off the screen before you see it.

       First, we need to empty the console input buffer to flush
       out any keystrokes entered before this point */
    Status = ST->ConIn->Reset(ST->ConIn, FALSE);
    if (EFI_ERROR(Status))
        return Status;

    /* Now wait until a key becomes available.  This is a simple
       polling implementation.  You could try and use the WaitForKey
       event instead if you like */
    while ((Status = ST->ConIn->ReadKeyStroke(ST->ConIn, &Key)) == EFI_NOT_READY) ;

    return Status;
}
```markdown
### gnu-efi/lib/data.c

Developers will also need bring in the data.c file from the gnu-efi distribution, as this contains many predefined GUIDs for the various UEFI services. To avoid bloat and unnecessary dependencies on the rest of gnu-efi, it will need to be edited to remove the references to 'LibStubStriCmp', 'LibStubMetaiMatch', and 'LibStubStrLwrUpr' (simply set all the members of the LibStubUnicodeInterface structure be NULL).

### gnu-efi/lib/lib.h

data.c includes this file. It must be copied as-is to the source directory.

## Building

To build, use the cross-compiler:

```markdown
# compile: (flags before -o become CFLAGS in the Makefile)
x86_64-w64-mingw32-gcc -ffreestanding -Ipath/to/gnu-efi/inc -Ipath/to/gnu-efi/inc/x86_64 -Ipath/to/gnu-efi/inc/protocol -c -o hello.o hello.c
x86_64-w64-mingw32-gcc -ffreestanding -Ipath/to/gnu-efi/inc -Ipath/to/gnu-efi/inc/x86_64 -Ipath/to/gnu-efi/inc/protocol -c -o data.o path/to/gnu-efi/lib/data.c
# link: (flags before -o become LDFLAGS in the Makefile)
x86_64-w64-mingw32-gcc -nostdlib -Wl,-dll -shared -Wl,--subsystem,10 -e efi_main -o BOOTX64.EFI hello.o data.o
```markdown
Note here that '--subsystem 10' specifies an EFI application for ld.

### Under LLVM/clang

The build sequence under LLVM/clang is essentially the same, although there is the advantage of having *all* targets installed by default:

```
CFLAGS='-target x86_64-unknown-windows 
        -ffreestanding 
        -fshort-wchar 
        -mno-red-zone 
        -Ipath/to/gnu-efi/inc -Ipath/to/gnu-efi/inc/x86_64 -Ipath/to/gnu-efi/inc/protocol'
LDFLAGS='-target x86_64-unknown-windows 
        -nostdlib 
        -Wl,-entry:efi_main 
        -Wl,-subsystem:efi_application 
        -fuse-ld=lld-link'
clang $CFLAGS -c -o hello.o hello.c
clang $CFLAGS -c -o data.o path/to/gnu-efi/lib/data.c
clang $LDFLAGS -o BOOTX64.EFI hello.o data.o
```cpp
Passing '--target x86\_64-unknown-windows' to clang tells it to compile for x86\_64 "Windows". This is quite not the same as 64-bit UEFI PE yet, but as before the "freestanding" part makes it a good kernel image. An example of this toolchain is found in the [c-efi](https://github.com/c-util/c-efi) project.

Note the '-mno-red-zone' part used here as well -- it is a [bad idea](https://stackoverflow.com/questions/25787408/why-cant-kernel-code-use-a-red-zone) to use a red zone for kernel code if interrupts are to be implemented. It should be done with GCC as well, but read [Libgcc without red zone](../../Uncategorized/Libgcc_without_red_zone.md "Libgcc without red zone") for the extra work needed to be done.

## Creating the FAT image

:   *Main article:* [Bootable Disk](../../Booting_&_Firmware/Boot/Bootable_Disk.md "Bootable Disk")

Next, create a FAT filesystem image.

```
dd if=/dev/zero of=fat.img bs=1k count=1440
mformat -i fat.img -f 1440 ::
mmd -i fat.img ::/EFI
mmd -i fat.img ::/EFI/BOOT
mcopy -i fat.img BOOTX64.EFI ::/EFI/BOOT
```markdown
### Running as a USB stick image

The FAT image can either be written directly to a USB stick and used in in a UEFI machine, or it can be run directly in QEMU:

```
qemu-system-x86_64 -L OVMF_dir/ -pflash OVMF.fd -usb -usbdevice disk::fat.img
```markdown
### Creating and running the HD image

The HD image is a disk image in the [GPT](../../Uncategorized/GPT.md "GPT") format, with the FAT image specially identified as a 'EFI System Partition'.

```
mkgpt -o hdimage.bin --image-size 4096 --part fat.img --type system
qemu-system-x86_64 -L OVMF_dir/ -pflash OVMF.fd -hda hdimage.bin
```markdown
### Creating and running the CD image

The ISO image is a standard ISO9660 image which contains the FAT image as a file. A special El Torito option (-e) then points EFI aware systems to this image to be loaded. The CD image can either be burned to a CD and ran in a UEFI machine, or run directly in QEMU:

```asm
mkdir iso
cp fat.img iso
xorriso -as mkisofs -R -f -e fat.img -no-emul-boot -o cdimage.iso iso
qemu-system-x86_64 -L OVMF_dir/ -pflash OVMF.fd -cdrom cdimage.iso
```

## What to do next?

Developers may want to try using some more of the EFI boot services, e.g., to [read more files](../../Booting_&_Firmware/Firmware/Loading_files_under_UEFI.md "Loading files under UEFI") from the FAT image, manage memory, set up [graphical frame buffer](../../Hardware_&_Drivers/Video/GOP.md "GOP") etc. (see the [UEFI Specifications](http://www.uefi.org/specifications) page for further documentation of this).

There is also a finished app bare bone which supports both Linux and Windows (Visual Studio), see [uefi-simple](https://github.com/pbatard/uefi-simple).

## Common problems

Some UEFI hardware implementations require that the FAT image is in the FAT32 format (rather than FAT12 or FAT16). OVMF does not have this limitation, so developers will not see such a problem in QEMU. However, the minimum size of a FAT32 filesystem is around 32 MiB, so developers will need to generate a much larger image and pass the '-F' option to mformat.

## See also

* [UEFI](../../Booting_&_Firmware/Firmware/UEFI.md "UEFI")
* [UEFI ISO Bare Bones](UEFI_ISO_Bare_Bones.md "UEFI ISO Bare Bones")
* [GNU-EFI](../../Uncategorized/GNU-EFI.md "GNU-EFI")
* [POSIX-UEFI](../../Booting_&_Firmware/Firmware/POSIX-UEFI.md "POSIX-UEFI")

Retrieved from "<https://wiki.osdev.org/index.php?title=UEFI_App_Bare_Bones&oldid=27224#Creating_and_running_the_CD_image>"
