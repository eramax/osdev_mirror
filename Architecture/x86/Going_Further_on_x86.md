---
title: "Going Further on x86"
date: "23 April 2024, at 14:07."
---

| Difficulty level |
| --- |
| [Difficulty 2.png](../../Uncategorized/Difficulty_2.png.md) Medium |

| [Kernel Designs](../../OS_Development_&_Theory/OS_Design/Kernels.md "Kernels") |
| --- |
| Models |
| [Monolithic Kernel](../../OS_Development_&_Theory/OS_Design/Monolithic_Kernel.md "Monolithic Kernel")  [Microkernel](../../OS_Development_&_Theory/OS_Design/Microkernel.md "Microkernel")  [Hybrid Kernel](../../OS_Development_&_Theory/OS_Design/Hybrid_Kernel.md "Hybrid Kernel")  [Exokernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Nano/Picokernel](../../OS_Development_&_Theory/OS_Design/Nanokernel.md "Nanokernel")  [Cache Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Virtualizing Kernel](../../OS_Development_&_Theory/OS_Design/Exokernel.md "Exokernel")  [Megalithic Kernel](../../OS_Development_&_Theory/OS_Design/Megalithic_Kernel.md "Megalithic Kernel")  [Multikernel](../../OS_Development_&_Theory/OS_Design/Multikernel.md "Multikernel") |
| Other Concepts |
| [Modular Kernel](../../OS_Development_&_Theory/OS_Design/Modular_Kernel.md "Modular Kernel")  [Higher Half Kernel](../../OS_Development_&_Theory/OS_Design/Higher_Half_Kernel.md "Higher Half Kernel")  [64-bit Kernel](../../OS_Development_&_Theory/OS_Design/Creating_a_64-bit_kernel.md "Creating a 64-bit kernel") |

You have completed [Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones") for [x86](X86.md "X86"). Now what, you may be wondering. Welcome to the OS development world!

The following guide assumes you are doing the things discussed below in order from top to down. Before starting implementing things from this, it is advised that you read it whole to get a broader perspective.

## Contents

* [1 Preparing For Real](Going_Further_on_x86.md)
* [2 Design Considerations](Going_Further_on_x86.md)
  + [2.1 Code Structuring](Going_Further_on_x86.md)
  + [2.2 Future Proofing](Going_Further_on_x86.md)
  + [2.3 Multithreading](Going_Further_on_x86.md)
  + [2.4 Hardware Abstraction](Going_Further_on_x86.md)
  + [2.5 Algorithms](Going_Further_on_x86.md)
* [3 Paging](Going_Further_on_x86.md)
  + [3.1 Higher Half](Going_Further_on_x86.md)
  + [3.2 Permissions](Going_Further_on_x86.md)
* [4 More x86 Specific Things](Going_Further_on_x86.md)
  + [4.1 Segments](Going_Further_on_x86.md)
  + [4.2 Interrupts](Going_Further_on_x86.md)
  + [4.3 Timers](Going_Further_on_x86.md)
  + [4.4 Getting Keyboard Input](Going_Further_on_x86.md)
* [5 Memory Management](Going_Further_on_x86.md)
  + [5.1 Getting the Memory Map](Going_Further_on_x86.md)
  + [5.2 Physical Memory Manager](Going_Further_on_x86.md)
  + [5.3 Virtual Memory Allocator](Going_Further_on_x86.md)
  + [5.4 Heap Allocator](Going_Further_on_x86.md)
* [6 Scheduler](Going_Further_on_x86.md)
  + [6.1 Multiprocessing](Going_Further_on_x86.md)
  + [6.2 Priority Levels](Going_Further_on_x86.md)
  + [6.3 Thread Lists](Going_Further_on_x86.md)
* [7 Conclusion](Going_Further_on_x86.md)

## Preparing For Real

Before going any further:

* You should grab a copy of the Intel manuals. Most of the processor-specific things discussed below are best described in the Intel manuals.
* You should ensure you have enough patience and time. Operating system development is one of the most time-consuming projects.

## Design Considerations

Designing the operating system as a whole, and part to part, is a tricky, yet important task to accomplish.

### Code Structuring

You should decide how your code should be structured. Consider that you will eventually port your operating system to different architectures, with different assembly instructions, with different initialisation sequences, with different hardware, with different memory structures, etc. You have to ensure you don't mix files from one architecture with files from another architecture. [Meaty Skeleton](../../Misc_&_Community/Tutorials/Meaty_Skeleton.md "Meaty Skeleton") serves as a minimal example of how to structure your code.

### Future Proofing

Consider that you will eventually want to add new features to the whole range of kernel interfaces. Therefore, you have to make sure it is easy to refactor them without breaking the dependant interfaces.

### Multithreading

Realise that, in some time from now, you will not run your code in a single thread, but it **will** be running in parallel with other threads and with other processors, meaning that it will be eventually preempted during a critical operation, and that some other thread will be able to corrupt the saved state.

### Hardware Abstraction

Realise that not every piece of hardware is present in every computer, so you might want to abstract it through a [Hardware Abstraction Layer](../../Hardware_&_Drivers/Other_Hardware/Hardware_Abstraction_Layer.md "Hardware Abstraction Layer"). For example [PIT](../../Hardware_&_Drivers/Timers/PIT.md "PIT") and [HPET](../../Hardware_&_Drivers/Timers/HPET.md "HPET") are two timers, which you might want to abstract into a single timing interface.

### Algorithms

For every task, find the algorithm that gets the most points from every aspect that matters to you (for example simplicity, speed, memory usage, etc).

## Paging

[Paging](../../OS_Development_&_Theory/Memory_Management/Paging.md "Paging") is nice because it lets you map memory however you want and it lets processes see the full address space. It also provides advanced protection capabilities. You may wish to enable it early in boot.s.

### Higher Half

You should continue with a [higher half kernel](../../OS_Development_&_Theory/OS_Design/Higher_Half_Kernel.md "Higher Half Kernel"), so user-space programs can be loaded at 4 MiB (or lower if you like) without conflicting with the kernel binary. An important decision to take is where to exactly map the kernel.

Many prefer mapping the kernel to 0x80000000, leaving 2 GiB for kernel data and 2 GiB for processes. This can allow a monolithic kernel to cache large files or filesystem structures.

Others prefer mapping it to 0xC0000000, leaving 1 GiB for kernel data and 3 GiB for processes. Their main argument is that it integrates better with [PAE](../../Uncategorized/PAE.md "PAE"), since the whole kernel space fits exactly in one page directory.

Some others go extreme and map the kernel at 0xE0000000, leaving the tight space of 512 MiB for kernel data and 3.5 GiB for processes. Their main argument is that user-space should be able to use as much memory as possible.

### Permissions

[Bare Bones](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones") taught you to use an [ELF](../../Development_Tools_&_Languages/Formats/ELF.md "ELF") binary for the kernel. Do you know what do .text, .data, .rodata, .bss mean? Right, they are the sections of the executable. In .text the instructions for the processor are stored, in .data there is data, in .rodata there is read-only data, in .bss there is uninitialised data. There may be more sections, but let's focus on these for now.

Each of these sections should have different permissions applied, for example .text should be read-only, .data should be read-write, .rodata should be read-only, and .bss should be read-write. For these changes to take effect in kernel-space, you have to set the WP bit in the appropriate register. Make sure you disable execution of non-.text sections in [x86-64](X86-64.md "X86-64") and [PAE](../../Uncategorized/PAE.md "PAE") modes.

To facilitate setting permissions on sections you can do the following:

* Tell the linker to align them at 4 KiB boundaries, so sections occupy whole pages.
* Tell the linker to insert symbols indicating the start and end addresses of specific sections, so you can access them from your mapping code.

## More x86 Specific Things

An operating system should be self-reliant as much as possible. The bootloader may have left the environment in a "working" state, but it is not convenient in the long run.

### Segments

Create a [GDT](../../OS_Development_&_Theory/Memory_Management/GDT.md "GDT") before the first segment change, because the one that [GRUB](../../Booting_&_Firmware/Bootloaders/GRUB.md "GRUB") has setup is no longer valid (the entries are simply cached in the processor still, that's why it "works").

You need at least these entries: null segment entry, kernel code segment entry, kernel data segment entry, user code segment entry, user data segment entry, [task state segment](../../OS_Development_&_Theory/Processes_&_Threads/Task_State_Segment.md "Task State Segment") entry.

### Interrupts

Every real operating system handles [exceptions](../../OS_Development_&_Theory/Interrupts/Exceptions.md "Exceptions") (for example [page faults](../../OS_Development_&_Theory/Interrupts/Exceptions.md "Exceptions")), and reads from peripherals only when data is received (instead of polling).

Create an [IDT](../../OS_Development_&_Theory/Interrupts/IDT.md "IDT"). Write interrupt handlers. Enable an interrupt controller (for example [PIC](../../OS_Development_&_Theory/Interrupts/PIC.md "PIC") or [APIC](../../OS_Development_&_Theory/Interrupts/APIC.md "APIC")).

Make sure to save all registers at the start of the interrupt handlers, and restore them at the end of the interrupt handlers. Keep also in mind that some exceptions cause an error code to be pushed to the stack, while some others do not.

### Timers

Initialise a timer to be able to keep track of timing. Consider which timer you would like to support first (most beginners go with [PIT](../../Hardware_&_Drivers/Timers/PIT.md "PIT"), although it is ancient), and how would you like to set it up (most set it up to tick at a convenient interval, like 1 ms or 10 ms). However, make sure you abstract the interface so adding support for more timers is easier.

### Getting Keyboard Input

:   *Main article:* [PS/2 Keyboard](../../Hardware_&_Drivers/Input/2_Keyboard_1.md "PS/2 Keyboard")

It is important to allow the user to be able to interact with the operating system. The keyboard can be read using an IO Port, however you will need to set up interrupts for proper keyboard support.

## Memory Management

Soon you will need to allocate something whose size is not known at compile time. This is where the [memory manager](../../OS_Development_&_Theory/Memory_Management/Memory_Management.md "Memory Management") comes in.

### Getting the Memory Map

You first need to [obtain the memory map](../../OS_Development_&_Theory/Memory_Management/Detecting_Memory_(x86).md "Detecting Memory (x86)"), so you know which physical areas are free. Then you build on top of that.

### Physical Memory Manager

You for sure also need a list of free physical pages, so you know which physical page frames to allocate next.

A common way to do it is to create a linked list, that is to store the physical address of the next free page at the start of the previous free page, so only free memory is used to store it. However, you have paging enabled, so you can't arbitrarily write to every part of memory. You can instead map a page frame at a time, and write to it the address of the next free page. Alternatively, you can have a separate mapping for all physical memory in the higher half: it is especially common in 64-bit kernels because it simplifies the design with very little downsides.

### Virtual Memory Allocator

You will also need a way to allocate virtual pages for mapping physical memory, instead of hard-coded values. Get a way to track which parts of the address space are used, and which aren't.

There are multiple ways to track the address space. Modern operating systems like Linux and Windows use AVL trees, but you can also use whatever data structure you like.

### Heap Allocator

You will certainly want a [heap](../../OS_Development_&_Theory/Memory_Management/Heap.md "Heap") as well, or do you want to keep allocating with 4KB granularity at a time? Start by implementing a very simple (but slow) linked list heap. You can then get to the more complicated designs, like separate block sizes for different buckets, etc. You should also keep in mind that eventually your heap will get out of memory, so you need to implement heap expansion.

Or you might opt for another design which involves a [Slab Allocator](https://en.wikipedia.org/wiki/Slab_allocation).

## Scheduler

No operating system is real if it cannot schedule tasks. Every modern desktop operating system should allow browsing the web, while rendering a 3D scene, while sorting data in a spreadsheet, while writing a large file to the disk. This is taken care by the [scheduler](../../OS_Development_&_Theory/Processes_&_Threads/Scheduler.md "Scheduler").

### Multiprocessing

Be prepared for [multiprocessing](../../OS_Development_&_Theory/Processes_&_Threads/Multiprocessing.md "Multiprocessing"). A scheduler that is not ready for multiprocessing will probably be fully rewritten.

### Priority Levels

Design the scheduler in a way, so threads can have different priority levels.

### Thread Lists

It is generally recommended there are different lists of threads for each state and priority level. This way, the scheduling code does not have to look through every thread for a high priority one, then possibly fail to find one, then iterate the thread list again to find a somewhat lower priority thread, then possibly fail again, etc. This means the scheduler code runs faster, since the lack of a thread of a specific priority level can be detected immediately, while also not iterating through inactive threads.

## Conclusion

Operating system development is not easy and is not hard. It's pretty hard. The above (incomplete) list is nothing compared to the complexity involved in a mature operating system.

Retrieved from "<https://wiki.osdev.org/index.php?title=Going_Further_on_x86&oldid=28742>"
