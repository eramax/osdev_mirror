---
title: "Processes and Threads"
date: "27 October 2021, at 21:12."
---

## Contents

* [1 Processes/Tasks](Processes_and_Threads.md)
* [2 Threads](Processes_and_Threads.md)
* [3 Task Models](Processes_and_Threads.md)
* [4 Scheduling](Processes_and_Threads.md)
* [5 See Also](Processes_and_Threads.md)

## Processes/Tasks

**Processes** are running programs, including code, data, heap, and [stack](../../Uncategorized/Stack.md "Stack"). In most implementations (but not always), each process has its own virtual address space (i.e. its own logical address-to-physical memory mapping) and its own set of system resources (files, environment variable, etc.). It is fairly common to for each process to have several threads (see below). This way there is a process to maintain the address space and several threads to control the process' execution.

## Threads

:   *Main article:* [Thread](Thread.md "Thread")

A **thread** is a control flow in an executable image. Threads can be "user level" (i.e., the process handles multiple threads within itself) or "kernel level" (i.e., the OS scheduler handles multiple threads within a single process). Two threads from the same process naturally share the same code and global data but are given different [stacks](../../Uncategorized/Stack.md "Stack") so that they do not interfere with each other's local variable and may have their own call chain.

## Task Models

* [Monotasking Systems](Monotasking_Systems.md "Monotasking Systems")
* [Multitasking Systems](Multitasking_Systems.md "Multitasking Systems")
* [Real-Time Systems](../../Hardware_&_Drivers/Timers/Real-Time_Systems.md "Real-Time Systems")
* [Continuation Systems](../../Uncategorized/Continuation_Systems.md "Continuation Systems")

## Scheduling

* [Context Switching](Context_Switching.md "Context Switching")
* [Scheduling Algorithms](Scheduling_Algorithms.md "Scheduling Algorithms")
* [Multiprocessor Scheduling](Multiprocessor_Scheduling.md "Multiprocessor Scheduling")
* [Blocking Process](Blocking_Process.md "Blocking Process")

## See Also

* [Kernel Multitasking](Kernel_Multitasking.md "Kernel Multitasking")
* [Cooperative Multitasking](Cooperative_Multitasking.md "Cooperative Multitasking") tutorial
* [IPC](../IPC/IPC.md "Category:IPC")
* [Synchronization](../../Uncategorized/Synchronization.md "Category:Synchronization")

Retrieved from "<https://wiki.osdev.org/index.php?title=Processes_and_Threads&oldid=26612>"
