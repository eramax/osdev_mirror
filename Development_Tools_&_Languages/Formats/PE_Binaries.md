---
title: "PE"
date: "16 June 2025, at 16:23."
---

| [Executable Formats](Executable_Formats.md "Executable Formats") |
| --- |
| Microsoft |
| **16 bit:**  [COM](../../Uncategorized/COM.md "COM")  [MZ](../../Uncategorized/MZ.md "MZ")  [NE](../../Uncategorized/NE.md "NE")  **Mixed (16/32 bit):**  [LE](../../Uncategorized/LE.md "LE")  **32/64 bit:**  PE  [COFF](COFF.md "COFF") |
| \*nix |
| [a.out](../../Architecture/x86/A.out.md "A.out")  [ELF](ELF.md "ELF") |
| Apple |
| [Mach-O](Mach-O.md "Mach-O") |

With Windows 9x/[NT](https://wiki.osdev.org/index.php?title=Windows_NT&action=edit&redlink=1 "Windows NT (page does not exist)"), a new executable file type was required. Thus was born the "PE" Portable Executable, which is still in use. Unlike its predecessors, WIN-PE is a true 32bit file format, supporting relocatable code. It does distinguish between TEXT, DATA, and BSS. It is, in fact, a bastardized version of the [COFF](COFF.md "COFF") format.

If you did set up a [Cygwin](../../Uncategorized/Cygwin.md "Cygwin") environment on your Windows machine, "PE" is the target format for your Cygwin GCC toolchain, which causes the unaware some headache when trying to link parts build under Cygwin with parts build under Linux or BSD (which use the ELF target by default). (Hint: You have to build a [GCC Cross-Compiler](../Toolchain/GCC_Cross-Compiler.md "GCC Cross-Compiler"))

The PE format is used by Windows 95 and higher, Windows NT 3.1 and higher, the Mobius, ReactOS and [UEFI](../../Booting_&_Firmware/Firmware/UEFI.md "UEFI"). The PE format is also used as a container for .NET assemblies by both the Microsoft .Net CLI and Mono, in which case it doesn't actually store executable data but .Net metadata with IL attached to it.

## Contents

* [1 Inside the PE file](#inside-the-pe-file)
  + [1.1 Overview](#overview)
  + [1.2 DOS Stub](#dos-stub)
  + [1.3 PE header](#pe-header)
    - [1.3.1 Optional header](#optional-header)
    - [1.3.2 Data Directories](#data-directories)
  + [1.4 Sections](#sections)
    - [1.4.1 Section header](#section-header)
    - [1.4.2 In asm linkage](#in-asm-linkage)
    - [1.4.3 Position Independent Code](#position-independent-code)
  + [1.5 Export table](#export-table)
  + [1.6 Signed PE with Attribute Certificate Table](#signed-pe-with-attribute-certificate-table)
  + [1.7 CLI / .Net](#cli-net)
* [2 Loading a PE file](#loading-a-pe-file)
* [3 64 bit PE](#64-bit-pe)
* [4 See Also](#see-also)

# Inside the PE file

Below will attempt to explain the various concepts and parts that make up a PE file rather than the exact data structures inside of them since that would certainly take up too much space. The reasoning is that most resources on PE files tend to just dump a bunch of data structures in your face without fully explaining what they are for. So by reading the following and knowing what a PE file consists of you will have a better understanding of what to expect and how to utilize PE file resources.

## Overview

The PE file consists of several parts. They are briefly sumarized below, then more detail is entered on each part.
Here are the definitions for the field types. PE files are stored in little-endian order, the same byte order as an x86.

![![](../../assets/images/PEFigure1.jpg)](File/PEFigure1.jpg)

An overview of the format

## DOS Stub

The PE format begins with a MS-DOS stub (a header plus executable code) which makes it a valid MS-DOS executable. The MS-DOS header begins with the magic code 0x5A4D and is 64 bytes long, followed by real-mode executable code. The standard stub used almost universally is 128-bytes long (including header and executable code) and simply outputs "This program cannot be run in DOS mode." Despite many utilities that with PE files are hard coded to expect the PE header to start at exactly 128 bytes in, this is incorrect since in some linkers, including Microsoft's own [Link](../../Uncategorized/Link.md "Link"), it is possible to replace the MS-DOS stub with one of your own choosing, and many older programs did this to allow the developer to bundle a MS-DOS and Windows version into a single file. The correct way is to read a formerly reserved 4-byte address inside the MS-DOS header located at 0x3C (field commonly known as e\_lfanew) which contains the address at which PE file signature is found, and PE file header follows immediately. Usually this is a pretty standard value (most of the time this field is set to 0xE8 by the default link.exe stub). Microsoft seemingly recommends aligning the PE header on an 8 byte boundary (<https://web.archive.org/web/20160609191558/http://msdn.microsoft.com/en-us/gg463119.aspx>, page 10, figure 1).

## PE header

The PE header contains information that concerns the entire file rather than individual pieces that will be coming up later. The bare minimum header contains a 4-byte signature (0x00004550), the machine type/architecture of the executable code inside, a time stamp, a pointer to symbols, as well as various flags (is the file an executable, DLL, can the application handle addresses above 2GB, does the file needed be copy to the swap file if ran from a removable device, etc). Unless you're using a really stripped down statically linked PE file to save memory with a hard coded entry point and no resources, then the PE header alone isn't enough.

```makefile
// 1 byte aligned
struct PeHeader {
	uint32_t mMagic; // PE\0\0 or 0x00004550
	uint16_t mMachine;
	uint16_t mNumberOfSections;
	uint32_t mTimeDateStamp;
	uint32_t mPointerToSymbolTable;
	uint32_t mNumberOfSymbols;
	uint16_t mSizeOfOptionalHeader;
	uint16_t mCharacteristics;
};
```markdown
### Optional header

The optional PE header follows directly after the standard PE header. It's size is specified in the PE header which you can also use to tell if the optional header exists. The optional PE header begins with a 2-byte magic code representing the architecture (0x010B for PE32, 0x020B for PE64, 0x0107 ROM). This can be used in conjunction with the machine type to see in the PE header to detect if the PE file is running on a compatible system. There are a few other useful memory-related variables including the size and virtual base of the code and data, as well as the application's version number (completely user specified, some update utilities use this to detect if a newer version is available), entry point, and how many directories there are (see below).

Part of the optional header is NT-specific. This include the subsystem (console, driver, or GUI application), how much stack and heap space to reserve, and the minimum required Operating System, subsystem and Windows version. You can use your own values for all of these depending on the needs of your OS.

```makefile
// 1 byte aligned, 96 bytes
struct Pe32OptionalHeader {
	uint16_t mMagic; // 0x010b - PE32
	uint8_t  mMajorLinkerVersion;
	uint8_t  mMinorLinkerVersion;
	uint32_t mSizeOfCode;
	uint32_t mSizeOfInitializedData;
	uint32_t mSizeOfUninitializedData;
	uint32_t mAddressOfEntryPoint;
	uint32_t mBaseOfCode;
	uint32_t mBaseOfData;
	uint32_t mImageBase;
	uint32_t mSectionAlignment;
	uint32_t mFileAlignment;
	uint16_t mMajorOperatingSystemVersion;
	uint16_t mMinorOperatingSystemVersion;
	uint16_t mMajorImageVersion;
	uint16_t mMinorImageVersion;
	uint16_t mMajorSubsystemVersion;
	uint16_t mMinorSubsystemVersion;
	uint32_t mWin32VersionValue;
	uint32_t mSizeOfImage;
	uint32_t mSizeOfHeaders;
	uint32_t mCheckSum;
	uint16_t mSubsystem;
	uint16_t mDllCharacteristics;
	uint32_t mSizeOfStackReserve;
	uint32_t mSizeOfStackCommit;
	uint32_t mSizeOfHeapReserve;
	uint32_t mSizeOfHeapCommit;
	uint32_t mLoaderFlags;
	uint32_t mNumberOfRvaAndSizes;
};
```

The PE32+ optional header is similar but slightly different: there is no `mBaseOfData` and `mImageBase` and `mSizeOf{Stack,Heap}{Reserve,Commit}` is 64 instead of 32 bits.

```makefile
// 1 byte aligned, 112 bytes
struct Pe32PlusOptionalHeader {
	uint16_t mMagic; // 0x020b - PE32+ (64 bit)
	uint8_t  mMajorLinkerVersion;
	uint8_t  mMinorLinkerVersion;
	uint32_t mSizeOfCode;
	uint32_t mSizeOfInitializedData;
	uint32_t mSizeOfUninitializedData;
	uint32_t mAddressOfEntryPoint;
	uint32_t mBaseOfCode;
	uint64_t mImageBase;
	uint32_t mSectionAlignment;
	uint32_t mFileAlignment;
	uint16_t mMajorOperatingSystemVersion;
	uint16_t mMinorOperatingSystemVersion;
	uint16_t mMajorImageVersion;
	uint16_t mMinorImageVersion;
	uint16_t mMajorSubsystemVersion;
	uint16_t mMinorSubsystemVersion;
	uint32_t mWin32VersionValue;
	uint32_t mSizeOfImage;
	uint32_t mSizeOfHeaders;
	uint32_t mCheckSum;
	uint16_t mSubsystem;
	uint16_t mDllCharacteristics;
	uint64_t mSizeOfStackReserve;
	uint64_t mSizeOfStackCommit;
	uint64_t mSizeOfHeapReserve;
	uint64_t mSizeOfHeapCommit;
	uint32_t mLoaderFlags;
	uint32_t mNumberOfRvaAndSizes;
};
```markdown
### Data Directories

While technically part of the optional header and follows directly after it is a list of entries pointing to data directories (only in executable images and DLLs). Because the optional header can vary in size, you only need to pay attention to the directories that exist and you expect, since it is likely that new data directories will be added to the PE specification in the future (.Net is an example of one that was recently added). Each data directory is referenced as an 8-byte entry in the optional header. The first 4 bytes is the Relative Virtual Address, or RVA (see Sections below), of the directory, and the last 4 bytes is the size of the directory.

Each data directory that the entries point to have their own format. Data directories are used to describe import tables for dynamic linking, a table of resources that are embedded inside of the PE file, debug information (line numbers and break points), the CLI .Net header.

While most executables contain 16 entries (of which the first 15 have known meanings), the actual number of entries is stored in mNumberOfRvaAndSizes. If, for example, mNumberOfRvaAndSizes equals 2, no address and size are stored for the resource table, exception table, or any subsequent tables.

| Index | Position | | Contents | Section | Notes |
| --- | --- | --- | --- | --- | --- |
| PE | PE32+ |
| 0 | 96 | 112 | export table RVA & size | .edata |  |
| 1 | 104 | 120 | import table RVA & size | .idata |  |
| 2 | 112 | 128 | resource table RVA & size | .rsrc |  |
| 3 | 120 | 136 | exception table RVA & size | .pdata |  |
| 4 | 128 | 144 | certificate table offset (not RVA!) & size |  | see [Signed PE](PE_Binaries.md) below |
| 5 | 136 | 152 | base relocation table RVA & size | .reloc |  |
| 6 | 144 | 160 | debug data RVA & size | .debug |  |
| 7 | 152 | 168 | architecture, reserved |  | both fields must be zero |
| 8 | 160 | 176 | global pointer register value RVA & size |  | size is always 0 |
| 9 | 168 | 184 | thread local storage (TLS) table RVA & size | .tls |
| 10 | 176 | 192 | load configuration table RVA & size |  |  |
| 11 | 184 | 200 | bound import table RVA & size |  |  |
| 12 | 192 | 208 | import address table (IAT) RVA & size |  |  |
| 13 | 200 | 216 | delay import descriptor RVA & size |  |  |
| 14 | 208 | 224 | Common Language Runtime (CLR) header RVA & size | .cormeta |  |
| 15 | 216 | 232 | reserved |  | both fields must be zero |

The *Section* column contains the section name where that table is most commonly located.

## Sections

A PE file is made up of sections which consist of a name, offset within the file, virtual address to copy to, as well as the size of the section in the file and in virtual memory (which may differ, in which case the difference should be cleared 0s), and associated flags. The sections usually follow universal naming (".text", ".rsrc", etc), but this can also vary between linker and in some cases can be user-defined, so it is better to depend on the flags to tell if a section is executable or writable. However in saying that, if you have custom data that you wish to embed inside of the executable, then placing it inside of a section and identifying it by the section's name can be a good idea since you won't be changing the PE format and your executable will remain compatible with PE tools.

The Relative Virtual Base is a phrase that comes up a lot in PE documentation. The RVA is the address at where something exists once it's loaded into memory, rather than an offset into the file. To calculate the file's address from an RVA without actually loading the sections into memory, you can use the table of section entries. By using the virtual address and size of each section you can find which section the RVA belongs to, then subtract the difference between the section's virtual address and file offset.

### Section header

Each section has an entry in section header table.

```makefile
struct IMAGE_SECTION_HEADER { // size 40 bytes
	char[8]  mName;
	uint32_t mVirtualSize;
	uint32_t mVirtualAddress;
	uint32_t mSizeOfRawData;
	uint32_t mPointerToRawData;
	uint32_t mPointerToRelocations;
	uint32_t mPointerToLinenumbers;
	uint16_t mNumberOfRelocations;
	uint16_t mNumberOfLinenumbers;
	uint32_t mCharacteristics;
};
```cpp
Sometimes, especially in early PE files (Windows NT 3.1 era), mVirtualSize is 0. In that case, the virtual size can be found heuristically as follows:

1. sort sections by mVirtualAddress, then by mVirtualSize
2. if a section's mVirtualSize is 0, do the following:
   1. round up mSizeOfRawData to the next multiple of mSectionAlignment (from Pe32OptionalHeader or Pe32PlusOptionalHeader)
   2. if this intersects with the next section (thisSection.mVirtualAddress + calculatedVirtualSize > nextSection.mVirtualAddress), shorten the section accordingly (calculatedVirtualSize = nextSection.mVirtualAddress - thisSection.mVirtualAddress)

### In asm linkage

if in nasm you declare a block of code like this:

```asm
segment .code
aAsmFunction:
;Do whatever
mov BYTE[aData], 0
ret
segment .data
aData: db 0xFF
```markdown
The *segments* will apear as *sections*. Using this it is possible to keep C and Asm seperate, as a linker will not automatically merge *.code* and *.text*, which is the normal output by C compilers.

### Position Independent Code

If each section specifies which virtual address to load it in to, you may be wondering how multiple DLLs can exist in one virtual address space without conflict. It is true that most code you'll find in a PE file (DLL or otherwise) is position dependent and linked to a specific address. However to resolve this issue there exist a structure called a Relocation Table that is attached to each section entry. The table is basically a HUGE long list of every address stored in that section so you can offset it to the location where you loaded the section.

Because addresses can point across section borders, relocations should be done after each section is loaded into memory. Then reiterate over each section, iterate through each address in the Relocation Table, find out what section that RVA exists in and add/subtract the offset between that section's linked virtual address and the section's virtual address you loaded it into.

## Export table

The export table can be found via the data directory entry with index 0. It starts with the following structure:

```asm
struct PEExportsTableHeader { // size 40 bytes
	uint32_t mExportFlags;
    uint32_t mTimeDateStamp;
    uint16_t mMajorVersion;
    uint16_t mMinorVersion;
    uint32_t mNameRVA;
    uint32_t mOrdinalBase;
    uint32_t mAddressTableEntryCount;
    uint32_t mNamePointerEntryCount;
    uint32_t mAddressTableRVA;
    uint32_t mNamePointerRVA;
    uint32_t mNameOrdinalTableRVA;
};
```

The exports themselves are stored in three tables:

| table | location RVA | number of elements | element type | description |
| --- | --- | --- | --- | --- |
| address table | mAddressTableRVA | mAddressTableEntryCount | uint32\_t | The index into this table is the ordinal (relative to mOrdinalBase). Each element is an RVA:  * If the RVA is 0, the given ordinal is unused. * If the RVA points at a location within the export table (according to the data directory entry), it is a forwarder. The RVA leads to a NUL-terminated string such as "kernelbase.CloseState", which means this image re-exports the symbol CloseState from kernelbase.dll. * If the RVA points at a location outside of the export table, it is pointing directly at the code or data.   As an example, if mOrdinalBase is 3 and the first two elements of the address table are both 0, then the table starts at ordinal 3; ordinal 3 and ordinal 4 are unused; and the next entry represents ordinal 5. |
| name pointer table | mNamePointerRVA | mNamePointerEntryCount | uint32\_t | Each element is an RVA that leads to a NUL-terminated string representing a symbol. The table is sorted by ASCII values to make binary searches possible. |
| name ordinal table | mNameOrdinalTableRVA | mNamePointerEntryCount | uint16\_t | Since the name pointer table is sorted by name, there needs to be an additional source of information to map names to ordinals. This is that table -- the name of the 3rd entry in the name pointer table corresponds to the ordinal in the 3rd entry in this table. The values in this table are relative to mOrdinalBase. |

To find an address if you know the name:

1. Perform a binary search through the name pointer table and remember the index.
2. Look up the relative ordinal in the name ordinal table at the index from step 1.
3. Look up the address in the address table at the index corresponding to the relative ordinal from step 2.

To find an address if you know the ordinal:

1. Subtract mOrdinalBase from the ordinal to get the relative ordinal.
2. Look up the address in the address table at the index corresponding to the relative ordinal from step 1.

To find a name if you know the ordinal:

1. Subtract mOrdinalBase from the ordinal to get the relative ordinal.
2. Scan the name ordinal table for the relative ordinal value from step 1 and remember the index.
3. Look up the name in the name pointer table at the index from step 2.

## Signed PE with Attribute Certificate Table

Many PE executable (most notably all Microsoft updates) are signed with a certificate. These information is stored in the Attribute Certificate Table, pointed by the Data Directory's 5th entry. It is important that for the Attribute Certificate Table no RVA is stored, rather a simple file offset. The format is concatenated signatures, each with the following structure:

| Offset | Size | Field | Description |
| --- | --- | --- | --- |
| 0 | 4 | dwLength | Specifies the length of the attribute certificate entry. |
| 4 | 2 | wRevision | Contains the certificate version number, magic 0x0200 (WIN\_CERT\_REVISION\_2\_0) |
| 6 | 2 | wCertificateType | Specifies the type of content in bCertificate, magic 0x0002 (WIN\_CERT\_TYPE\_PKCS\_SIGNED\_DATA) |
| 8 | x | bCertificate | Contains a PKCS#7 SignedData structure |

For [Secure Boot](../../Uncategorized/EFI.md) under [EFI](../../Uncategorized/EFI.md "EFI") such a signature is a must. It worth nothing that the PE format allows multiple certificates to be embedded in a single PE file, but UEFI firmware implementations usually only **allow one**, which must be signed by the Microsoft KEK. If the firmware allows installing more KEK (not typical), then you can use other certificates as well.

The bCertificate data is a PKCS#7 signature with certificate, encoded in ASN.1 format. Microsoft uses signtool.exe to create these signature entries, but an Open Source solution exists, called [sbsigntool](jk/sbsigntool.git.md) (also available on [github](https://github.com/imedias/sbsigntool) with debian packaging).

## CLI / .Net

CLI works alongside the PE format. Rather than being an extension to the format, it really exists as its own format inside of a format with a completely different way of storing tables and values. All the .Net data and headers exist inside of sections that are loaded into memory (they are loaded into memory since CLI involves heavy language reflection requiring the metadata without thrashing the disk). The second reason that the .Net metadata exists inside of the sections rather than the PE headers is because the PE loader actually has no concept of .Net at all. (Exception: There is a data directory entry pointing to the RVA of the CLI header so tools can easily access the .Net data without loading it into virtual memory.) In fact, I highly doubt the Windows kernel has any sort of concept of .Net at all. The way .Net works is by dynamically linking against the .Net runtime (mscoree.dll), and setting the entry point to a symbol (\_CorExeMain) that resolves to a location inside of mscoree.dll instead of the local executable. This means that Windows CE, WINE, and ReactOS can all load .Net assemblies once the .Net framework can be installed without any specific code.

# Loading a PE file

To load a PE file is quite simple;

1. Extract from the header the entry point, heap and stack sizes.

2. Iterate through each section and copy it from the file into virtual memory (although not required, it is good to clear the difference between the section size in memory and in the file to 0).

3. Find the address of the entry point by finding the correct entry in the symbol table.

4. Create a new thread at that address and begin executing!

To load a PE file that requires a dynamic DLL you can do the same, but check the Import Table (referred to by the data directory) to find what symbols and PE files are required, the Export Table (also referred to by the data directory) inside of that PE file to see where those symbols are and match them up once you've loaded that PE's sections into memory (and relocated them!) And lastly, beware that you'll have to recursively resolve each DLL's Import Tables as well, and some DLLs can use tricks to reference a symbol in the DLL loading it so make sure you don't get your loader stuck in a loop! Registering symbols loaded and making them global might be a good solution.

It may also be a good idea to check the *Machine* and *Magic* fields for validity, not just the PE signature. This way your loader won't try loading a 64 bit binary into 32 bit mode (this would be certain to cause an exception).

# 64 bit PE

64 bit PE's are extremely similar to normal PE's, but the machine type, if AMD64, is 0x8664, not 0x14c. This field is directly after the PE signature. The magic number also changes from 0x10b to 0x20b. The magic field is at the beginning of the optional header. Plus, the BaseOfData member of the optional header is non existent. This is because the ImageBase member is expanded to 64 bits. The BaseOfData is removed to make room for it

# See Also

* [Microsoft Learn PE Format Reference](https://learn.microsoft.com/en-us/windows/win32/debug/pe-format)
* MSDN Magazine: [Inside Windows: An In-Depth Look into the Win32 Portable Executable File Format](http://msdn.microsoft.com/en-us/magazine/cc301805.aspx)
* PE Specification: [latest edition, OOXML format](http://www.microsoft.com/whdc/system/platform/firmware/PECOFF.mspx), [1999 edition, DOC format](http://download.microsoft.com/download/e/b/a/eba1050f-a31d-436b-9281-92cdfeae4b45/pecoff.doc)
* <http://perso.wanadoo.fr/pierrelib/exec_formats/PE_v1.0.html>
* <http://perso.wanadoo.fr/pierrelib/exec_formats/OMF_v1.1.html>
* Someone's Perspective On PE32 Vs ELF32. - <http://forum.osdev.org/viewtopic.php?f=1&t=17686&p=133835#p133835>
* <http://www.ntcore.com/exsuite.php> - Great tool for Windows that lets you explore inside of a PE file (and .Net metadata) to understand how it's laid out.
* [BrokenThorn on the topic](http://www.brokenthorn.com/Resources/OSDevPE.html)
* [Graphical layout of relevant structures](https://www.openrce.org/reference_library/files/reference/PE%20Format.pdf)
* [Illustrative walkthrough of simple PE executable](https://code.google.com/p/corkami/wiki/PE101)
* [pefile](https://github.com/erocarrera/pefile) - handy python module for inspecting & manipulating PE files
* [php-winpefile](https://github.com/cubiclesoft/php-winpefile) - Powerful PHP command-line tool and several PHP classes for inspecting, manipulating, and even creating PE files and finding PE file artifacts.
* [Windows PE Artifact Library](https://github.com/cubiclesoft/windows-pe-artifact-library) - Over 375 carefully curated PE file artifacts that extensively cover the PE32 and PE32+ formats (plus some DOS and Win16 NE) for multiple architectures. Useful for seeing examples of what a bound imports table looks like, if a specific flag is ever used, or pretty much any option of the PE format.

Retrieved from "<https://wiki.osdev.org/index.php?title=PE&oldid=29556>"
