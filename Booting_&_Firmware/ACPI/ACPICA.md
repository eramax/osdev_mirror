---
title: "ACPICA"
date: "25 April 2025, at 13:37."
---

| [ACPI](ACPI.md "ACPI") |
| --- |
|  |
| [RSDP](RSDP.md "RSDP") |
| Fixed Tables |
| [BGRT](../../Uncategorized/BGRT.md "BGRT")  [FADT](FADT.md "FADT")  [MADT](MADT.md "MADT")  [RSDT](RSDT.md "RSDT")/[XSDT](../../Uncategorized/XSDT.md "XSDT")  [SRAT](../../Uncategorized/SRAT.md "SRAT")  [WAET](../../Uncategorized/WAET.md "WAET") |
| Differentiated Tables |
| [DSDT](DSDT.md "DSDT")  [SSDT](SSDT.md "SSDT")  [AML](AML.md "AML") |
| Tools/Libs |
| ACPICA  [uACPI](UACPI.md "UACPI")  [LAI](../../Uncategorized/LAI.md "LAI") |

The ACPI Component Architecture **ACPICA** provides an operating system (OS)-independent reference implementation of the [Advanced Configuration and Power Interface](ACPI.md "ACPI"). It can be adapted to any host OS. The ACPICA code is meant to be directly integrated into the host OS, as a kernel-resident subsystem. Hosting the ACPICA requires no changes to the core ACPICA code. However, it does require a small OS-specific interface layer, which must be written specifically for each host OS.

The complexity of the ACPI specification leads to a lengthy and difficult implementation in OS software. The purpose of the ACPI Component Architecture is to simplify ACPI implementations for operating system vendors (OSVs) by providing major portions of an ACPI implementation in OS-independent ACPI modules that can be easily integrated into any OS.

As said before you need to implement yourself a few functions that are part of the OS interface layer (OSL). Here are those functions:

## Contents

* [1 OS Layer](#os-layer)
  + [1.1 Environmental and ACPI Tables](#environmental-and-acpi-tables)
    - [1.1.1 AcpiOsInitialize](#acpiosinitialize)
    - [1.1.2 AcpiOsTerminate](#acpiosterminate)
    - [1.1.3 AcpiOsGetRootPointer](#acpiosgetrootpointer)
      * [1.1.3.1 UEFI](#uefi)
      * [1.1.3.2 Multiboot 2](#multiboot-2)
      * [1.1.3.3 Bare Metal - X86](#bare-metal-x86)
      * [1.1.3.4 Other Systems](#other-systems)
    - [1.1.4 AcpiOsPredefinedOverride](#acpiospredefinedoverride)
    - [1.1.5 AcpiOsTableOverride](#acpiostableoverride)
  + [1.2 Memory Management](#memory-management)
    - [1.2.1 AcpiOsMapMemory](#acpiosmapmemory)
    - [1.2.2 AcpiOsUnmapMemory](#acpiosunmapmemory)
    - [1.2.3 AcpiOsGetPhysicalAddress](#acpiosgetphysicaladdress)
    - [1.2.4 AcpiOsAllocate](#acpiosallocate)
    - [1.2.5 AcpiOsFree](#acpiosfree)
    - [1.2.6 AcpiOsReadable](#acpiosreadable)
    - [1.2.7 AcpiOsWritable](#acpioswritable)
    - [1.2.8 Caches](#caches)
  + [1.3 Multithreading and Scheduling Services](#multithreading-and-scheduling-services)
    - [1.3.1 AcpiOsGetThreadId](#acpiosgetthreadid)
    - [1.3.2 AcpiOsExecute](#acpiosexecute)
    - [1.3.3 AcpiOsSleep](#acpiossleep)
    - [1.3.4 AcpiOsStall](#acpiosstall)
  + [1.4 Mutual Exclusion and Synchronization](#mutual-exclusion-and-synchronization)
    - [1.4.1 AcpiOsCreateMutex](#acpioscreatemutex)
    - [1.4.2 AcpiOsDeleteMutex](#acpiosdeletemutex)
    - [1.4.3 AcpiOsAcquireMutex](#acpiosacquiremutex)
    - [1.4.4 AcpiOsReleaseMutex](#acpiosreleasemutex)
    - [1.4.5 AcpiOsCreateSemaphore](#acpioscreatesemaphore)
    - [1.4.6 AcpiOsDeleteSemaphore](#acpiosdeletesemaphore)
    - [1.4.7 AcpiOsWaitSemaphore](#acpioswaitsemaphore)
    - [1.4.8 AcpiOsSignalSemaphore](#acpiossignalsemaphore)
    - [1.4.9 AcpiOsCreateLock](#acpioscreatelock)
    - [1.4.10 AcpiOsDeleteLock](#acpiosdeletelock)
    - [1.4.11 AcpiOsAcquireLock](#acpiosacquirelock)
    - [1.4.12 AcpiOsReleaseLock](#acpiosreleaselock)
  + [1.5 Interrupt Handling](#interrupt-handling)
    - [1.5.1 AcpiOsInstallInterruptHandler](#acpiosinstallinterrupthandler)
    - [1.5.2 AcpiOsRemoveInterruptHandler](#acpiosremoveinterrupthandler)
* [2 Using ACPICA in your OS](#using-acpica-in-your-os)
  + [2.1 Visual Studio experience](#visual-studio-experience)
* [3 Code Examples](#code-examples)
  + [3.1 Power Off](#power-off)
* [4 External links](#external-links)

## OS Layer

There are at least 45 functions to be implemented (luckily most of them are really simple):

### Environmental and ACPI Tables

#### AcpiOsInitialize

```
ACPI_STATUS AcpiOsInitialize()
```

This is called during ACPICA Initialization. It gives the possibility to the OSL to initialize itself. Generally it should do nothing

#### AcpiOsTerminate

```
ACPI_STATUS AcpiOsTerminate()
```

This is called during ACPICA Shutdown (which is not the computer shutdown, just the ACPI). Here you can free any memory which was allocated in AcpiOsInitialize.

#### AcpiOsGetRootPointer

```
ACPI_PHYSICAL_ADDRESS AcpiOsGetRootPointer()
```

ACPICA leaves to you the job of finding the RSDP for platform compatibility.

Note: The ACPI specification is highly portable specification, however, it has a static part which is generally non-portable: the location of the Root System Descriptor Pointer. This pointer may be found in many different ways depending on the chipset. On PC-compatible computers (without EFI) it is located in lower memory generally somewhere between 0x80000 and 0x100000. However, even within the PC compatible platform, an EFI-enabled board will export the RSDP to the OS on when it loads it through the EFI system tables. Other boards on server machines which are not PC-compatibles, like embedded and handheld devices which implement ACPI will again, not all be expected to position the RSDP in the same place as any other board. The RSDP is therefore located in a chipset-specific manner; From the time the OS has the RSDP, the rest of ACPI is completely portable. However, the way the RSDP is found is not.

This would be the reason that the ACPICA code wouldn't try to provide routines to expressly find the RSDP in a portable manner. If your system uses EFI, locate it in the system tables or use Multiboot2 compliant loader, which provides the RSDP for you.

There are a couple of ways of doing this:

##### UEFI

The UEFI System Table contains a pointer to an array of **Configuration Tables**. You just need to find the entry matching the [RSDP](RSDP.md "RSDP"), which has a different GUID for the ACPI 1.0 format, vs ACPI 2.0 or later.

```cpp
static const EFI_GUID acpi_20 = { 0x8868e871,0xe4f1,0x11d3,\
{0xbc,0x22,0x00,0x80,0xc7,0x3c,0x88,0x81} };

static const EFI_GUID acpi_10 = { 0xeb9d2d30,0x2d88,0x11d3,\
{0x9a,0x16,0x00,0x90,0x27,0x3f,0xc1,0x4d} };

inline static bool operator ==(const EFI_GUID& lhs, const EFI_GUID& rhs) {
    return memcmp(&lhs, &rhs, sizeof(EFI_GUID)) == 0;
}

void* uefi_find_rsdp(EFI_SYSTEM_TABLE* ST)
{
	void* bestacpi = nullptr;
	for (size_t n = 0; n < ST->NumberOfTableEntries; ++n)
	{
	    if (ST->ConfigurationTable[n].VendorGuid == acpi_20)
		{
			bestacpi = ST->ConfigurationTable[n].VendorTable;
			break;
		}
		else if (ST->ConfigurationTable[n].VendorGuid == acpi_10)
		{
			bestacpi = ST->ConfigurationTable[n].VendorTable;
		}
	}
	return bestacpi;
}
```markdown
##### Multiboot 2

The [Multiboot 2](../Boot/Multiboot.md "Multiboot") specification allows for the ACPI RSDP to be passed as a tag.

##### Bare Metal - X86

On non-UEFI X86 systems, the RSDP can be found by searching the first megabyte of memory. More information can be found at [RSDP](RSDP.md "RSDP"), but ACPICA does provide a helper method that does this for you, **AcpiFindRootPointer.**

So on a BIOS X86 boot, you can just do:

```asm
ACPI_PHYSICAL_ADDRESS AcpiOsGetRootPointer() { 
    ACPI_PHYSICAL_ADDRESS Ret = 0; 
    AcpiFindRootPointer(&Ret); 
    return Ret;
}
```markdown
##### Other Systems

The x86 and UEFI mechanisms are specified in the ACPI specification. There is no standard for standalone providing of ACPI information in other architectures - in all likelihood, such a system will use UEFI anyway.

#### AcpiOsPredefinedOverride

```
ACPI_STATUS AcpiOsPredefinedOverride(const ACPI_PREDEFINED_NAMES *PredefinedObject, ACPI_STRING *NewValue)
```markdown
This function allows the host to override the predefined objects in the ACPI namespace. It is called when a new object is found in the ACPI namespace. However you can just put NULL in \*NewValue and return.

#### AcpiOsTableOverride

```
ACPI_STATUS AcpiOsTableOverride(ACPI_TABLE_HEADER *ExistingTable, ACPI_TABLE_HEADER **NewTable)
```markdown
The same of AcpiOsPredefinedOverride but for entire ACPI tables. You can replace them. Just put NULL in \*NewTable and return.

### Memory Management

#### AcpiOsMapMemory

```cpp
void *AcpiOsMapMemory(ACPI_PHYSICAL_ADDRESS PhysicalAddress, ACPI_SIZE Length)
```markdown
This is not really easy. ACPICA is asking you to map a physical address in the virtual address space. If you don't use paging, just return PhysicalAddress. You need:

1. To round Length up to the size of a page (Length can be 2, 1024 for example)
2. Find a range of virtual addresses where map the physical frames.
3. Map the physical frames to the virtual addresses choosen.
4. Return the virtual address plus the page offset of the physical address. (Eg. If you where asked to map 0x40E you have to return 0xF000040E and not just 0xF0000000)

#### AcpiOsUnmapMemory

```cpp
void AcpiOsUnmapMemory(void *where, ACPI_SIZE length)
```markdown
Unmap pages mapped using AcpiOsMapMemory. Where is the Virtual address returned in AcpiOsMapMemory and length is equal to the length of the same function. Just remove the virtual address form the page directory and set that virtual address as reusable.
**Note:** for the last two functions you might need a separated heap.

#### AcpiOsGetPhysicalAddress

```
ACPI_STATUS AcpiOsGetPhysicalAddress(void *LogicalAddress, ACPI_PHYSICAL_ADDRESS *PhysicalAddress)
```markdown
Get the physical address pointed by LogicalAddress and put it in \*PhysicalAddress. If you do not use paging just put LogicalAddress in \*PhysicalAddress

#### AcpiOsAllocate

```cpp
void *AcpiOsAllocate(ACPI_SIZE Size);
```

Dynamically allocate memory in the heap. Return NULL on error or end of memory. In other words:

```asm
return malloc(size)
```markdown
#### AcpiOsFree

```cpp
void AcpiOsFree(void *Memory);
```markdown
Free previously dynamically allocated memory.

#### AcpiOsReadable

```
BOOLEAN AcpiOsReadable(void *Memory, ACPI_SIZE Length)
```markdown
Check that the memory from Memory to (Memory + Length) is readable. This is never used (at least i did never see it used). However it should (on x86(\_64)) check that a the locations of memory are present in the paging structure.

#### AcpiOsWritable

```
BOOLEAN AcpiOsWritable(void *Memory, ACPI_SIZE Length)
```markdown
Check that the memory from Memory to (Memory + Length) is writable. This is never used (at least i did never see it used). However it should (on x86(\_64)) check that a the locations of memory are present in the paging structure and that they have the Write flag set.

#### Caches

ACPICA uses caches to make things faster. You can use your kernel's cache or just let ACPICA use its internal cache. To do so just define in your platform/ac*whatever*.h file

```
#define ACPI_CACHE_T                ACPI_MEMORY_LIST
#define ACPI_USE_LOCAL_CACHE        1
```markdown
### Multithreading and Scheduling Services

To use all the features of ACPICA you need Scheduling support too. ACPICA specifies Threads but if you have only processes, that should work too. If you don't have and don't plan to have a scheduler, you can only use the Table features of ACPICA.

#### AcpiOsGetThreadId

```
ACPI_THREAD_ID AcpiOsGetThreadId()
```

Return the unique ID of the running thread. In the Linux implementation:

```asm
return pthread_self();
```markdown
#### AcpiOsExecute

```
ACPI_STATUS AcpiOsExecute(ACPI_EXECUTE_TYPE Type, ACPI_OSD_EXEC_CALLBACK Function, void *Context)
```sql
Create a new thread (or process) with entry point at *Function* using parameter *Context*. *Type* is not really useful. When the scheduler chooses this thread it has to pass in *Context* to the first argument (RDI for x86-64, stack for x86-32 (using System V ABI) to have something like:

```sql
Function(Context);
```markdown
#### AcpiOsSleep

```cpp
void AcpiOsSleep(UINT64 Milliseconds)
```markdown
Put the current thread to sleep for *n* milliseconds.

#### AcpiOsStall

```cpp
void AcpiOsStall(UINT32 Microseconds)
```markdown
Stall the thread for *n* microseconds. Note: this should not put the thread in the sleep queue. The thread should keep on running. Just looping.

### Mutual Exclusion and Synchronization

Yes, you need Spinlocks, Mutexes and Semaphores too. Nobody said it was easy. :)

#### AcpiOsCreateMutex

```
ACPI_STATUS AcpiOsCreateMutex(ACPI_MUTEX *OutHandle)
```sql
Create space for a new Mutex using malloc (or eventually new) and put the address of the Mutex in \*OutHandle, return AE\_NO\_MEMORY if malloc or new return NULL. Else return AE\_OK like in most other functions.

#### AcpiOsDeleteMutex

```cpp
void AcpiOsDeleteMutex(ACPI_MUTEX Handle)
```markdown
This is far too complex to be explained here, so I'll leave this to your imagination.

#### AcpiOsAcquireMutex

```
ACPI_STATUS AcpiOsAcquireMutex(ACPI_MUTEX Handle, UINT16 Timeout)
```markdown
This would be silly too if not for the Timeout parameter. Timeout can be one of:

* 0: acquire the Mutex if it is free, but do not wait if it is not
* 1 - +inf: acquire the Mutex if it is free, but wait for *Timeout* milliseconds if it is not
* -1 (0xFFFF): acquire the Mutex if it is free, or wait until it became free, then return

#### AcpiOsReleaseMutex

```cpp
void AcpiOsReleaseMutex(ACPI_MUTEX Handle)
```markdown
Do you need explaination?

#### AcpiOsCreateSemaphore

```
ACPI_STATUS AcpiOsCreateSemaphore(UINT32 MaxUnits, UINT32 InitialUnits, ACPI_SEMAPHORE *OutHandle)
```sql
Create a new Semaphore with the counter initialized to *InitialUnits* and put its address in \*OutHandle. I don't know how tu use MaxUnits. The spec says: The maximum number of units this Semaphore will be required to accept.  
 However you should be ok if you ignore this.

#### AcpiOsDeleteSemaphore

```
ACPI_STATUS AcpiOsDeleteSemaphore(ACPI_SEMAPHORE Handle)
```markdown
-\_-

#### AcpiOsWaitSemaphore

```
ACPI_STATUS AcpiOsWaitSemaphore(ACPI_SEMAPHORE Handle, UINT32 Units, UINT16 Timeout)
```markdown
Just like AcpiOsAcquireMutex, same logic for *Timeout*. Units isn't used in the linux implementation. However it *should* be the number of times you have to call sem\_wait. I'm not sure about this. Someone should check

#### AcpiOsSignalSemaphore

```
ACPI_STATUS AcpiOsSignalSemaphore(ACPI_SEMAPHORE Handle, UINT32 Units)
```markdown
Opposite of Wait. *Units*: number of times you *should* call sem\_post.

#### AcpiOsCreateLock

```
ACPI_STATUS AcpiOsCreateLock(ACPI_SPINLOCK *OutHandle)
```sql
Create a new spinlock and put its address in \*OutHandle. Spinlock should disable interrupts on the current CPU to avoid scheduling and make sure that no other CPU will access the reserved area.

#### AcpiOsDeleteLock

```cpp
void AcpiOsDeleteLock(ACPI_HANDLE Handle)
```markdown
#### AcpiOsAcquireLock

```
ACPI_CPU_FLAGS AcpiOsAcquireLock(ACPI_SPINLOCK Handle)
```markdown
Lock the spinlock and return a value that will be used as parameter for ReleaseLock. It is mainly used for the status of interrupts before the lock was acquired.

#### AcpiOsReleaseLock

```cpp
void AcpiOsReleaseLock(ACPI_SPINLOCK Handle, ACPI_CPU_FLAGS Flags)
```markdown
Release the lock. *Flags* is the return value of AcquireLock. If you used this to store the interrupt state, now is the moment to use it.

### Interrupt Handling

#### AcpiOsInstallInterruptHandler

```
ACPI_STATUS AcpiOsInstallInterruptHandler(UINT32 InterruptLevel, ACPI_OSD_HANDLER Handler, void *Context)
```

ACPI sometimes fires interrupt. ACPICA will take care of them. *InterruptLevel* is the IRQ number that ACPI will use. Handler is an internal function of ACPICA which handles interrupts. Context is the parameter to be past to the Handler.
If you're lucky, your IRQ manager uses handlers of this form:

```
uint32_t handler(void *);
```

In this case just assign the handler to the IRQ number with that context. I wasn't as lucky so I did:

```cpp
#include <Irq.h>
ACPI_OSD_HANDLER ServiceRout;

InterruptState *AcpiInt(InterruptState *ctx, void *Context)
{
	ServiceRout(Context);
	return ctx;
}

UINT32 AcpiOsInstallInterruptHandler(UINT32 InterruptNumber, ACPI_OSD_HANDLER ServiceRoutine, void *Context)
{
	ServiceRout = ServiceRoutine;

	RegisterIrq(InterruptNumber, AcpiInt, Contex);
	return AE_OK;
}
```markdown
#### AcpiOsRemoveInterruptHandler

```
ACPI_STATUS AcpiOsRemoveInterruptHandler(UINT32 InterruptNumber, ACPI_OSD_HANDLER Handler)
```markdown
Just UnregisterIrq (InterruptNumber). Handler is provided in case you have an IRQ manager which can have many handlers for one IRQ. This would let you know which handler on that IRQ you have to remove.

## Using ACPICA in your OS

I didn't find any good description of integrating the ACPICA source code into an operating system, and the released package is basically just a bundle of C files with little organization. This is what I ended up having to do:

1. I copied the C files from dispatcher/, events/, executer/, hardware/, parser/, namespace/, utilities/, tables/, and resources/ into a single acpi folder.
2. I copied the header files from include/
3. I created my own header file based on aclinux.h where I ripped out all of the userspace stuff, then I changed around the rest to be appropriate to my OS's definitions.
4. I edited the include/platform/acenv.h file to remove the inclusion of aclinux.h and included my header file instead.
5. I copied over acenv.h, acgcc.h, and my header file over to my include/platform/ folder.

This is in addition to writing an AcpiOs interface layer, and it is not well indicated by the reference manual that you have to actually edit header files. Many of the macros defined in the headers are documented, though.

### Visual Studio experience

From Visual Studio, although there is little organization in the files, it is relatively easy to port. In the provided/generate directory, there is a VC 9.0 solution. The only project required for integration is "AcpiSubsystem". Copy this project along with all the files listed (you can keep the old directory structure). #define's can be used to configure certain aspects of it, and perhaps changing #ifdef WIN32 to #ifdef X86 might be a good idea (Win64 -> x64). Once this is done though the base of it is in place, and actypes.h is the only header file that needs any modification (that listed above). It might be an idea to change the option "Compile as C code" to default - it's all .c anyway. This allows you to add C++ to the project without problems. Once this is done, add OSL.c or OSLPP.cpp, write your OS layer and you are done.

## Code Examples

Here are some examples of different operations that ACPICA can help with.

### Power Off

To power off the machine:

```cpp
AcpiEnterSleepStatePrep(5);
cli(); // disable interrupts
AcpiEnterSleepState(5);
panic("power off"); // in case it didn't work!
```

## External links

* [ACPICA Website](https://acpica.org/)
* [ACPICA User Guide and Programmer Reference](https://cdrdv2.intel.com/v1/dl/getContent/772726). Explains how to integrate it in your OS. Any missing OS layer that isn't documented in this page, must be there.

Retrieved from "<https://wiki.osdev.org/index.php?title=ACPICA&oldid=29487>"
