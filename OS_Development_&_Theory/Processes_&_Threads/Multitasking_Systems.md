---
title: "Multitasking Systems"
date: "16 January 2025, at 16:04."
---

Multitasking Systems are operating systems (or even system extensions) which share available processor time between multiple tasks automatically.

## Contents

* [1 Types of Multitasking Systems](Multitasking_Systems.md)
  + [1.1 Cooperative Multitasking](Multitasking_Systems.md)
  + [1.2 Preemptive Multitasking](Multitasking_Systems.md)
  + [1.3 Real-Time Multitasking](Multitasking_Systems.md)
* [2 See Also](Multitasking_Systems.md)
  + [2.1 Articles](Multitasking_Systems.md)
  + [2.2 External Links](Multitasking_Systems.md)

## Types of Multitasking Systems

There are many ways multitasking can be achieved.

### Cooperative Multitasking

For [cooperative multitasking](Cooperative_Multitasking.md "Cooperative Multitasking"), a task uses the CPU until it voluntarily gives up the CPU (e.g. yields or exits). Examples of cooperative multitasking systems are pre-X MacOS, or Windows 3.x.

In some single language cooperative multitasking systems, such as Oberon and ruby, the compiler/interpreter automatically ensures that the code will periodically yield control; it allows such program to run multiple threads on operating systems such as DOS.

### Preemptive Multitasking

In a [preemptive multitasking](https://wiki.osdev.org/index.php?title=Preemptive_Multitasking&action=edit&redlink=1 "Preemptive Multitasking (page does not exist)") system, some task switches are not caused by the currently running task voluntarily giving up the CPU, and are done for one or more reasons (including when the task consumed the time it was given and/or when a higher priority task needed the CPU).

Examples include almost all modern operating systems - e.g. Linux, \*BSD, post-3.x Windows, BeOS, AmigaOS.

You can further subdivide these systems into those who can preempt tasks, and those who can preempt *the kernel itself*. Linux (pre-2.6 kernel) is an example of the former, while e.g. AmigaOS is an example for the latter. This is a major concern for multimedia applications or any "soft" [Real-Time Systems] because a non-preemptive kernel introduces latencies that can ruin such "near real-time" performance.

### Real-Time Multitasking

In a Real-Time Operating System (RTOS), the scheduler works in a specific kind of [preemptive multitasking](https://wiki.osdev.org/index.php?title=Preemptive_Multitasking&action=edit&redlink=1 "Preemptive Multitasking (page does not exist)") system. It is designed for applications requiring responses within a fixed time window and tight time constraints. These systems are crucial in fields where delay can result in failure of the application.

However, a Real-Time OS can also be slow. The main goal of a RTOS is to complete tasks within the scheduled timeframe. This means that it isn't any slower or any faster. A RTOS guarantees not speed, but reliability. It is crucial for applications that cannot tolerate delays, such as avionics and aerospace systems, embedded medical devices or automotive controls.

## See Also

### Articles

* [Context Switching](Context_Switching.md "Context Switching")
* [Monotasking Systems](Monotasking_Systems.md "Monotasking Systems")
* [Scheduling Algorithms](Scheduling_Algorithms.md "Scheduling Algorithms")
* [Kernel Multitasking](Kernel_Multitasking.md "Kernel Multitasking")

### External Links

* [Computer Multitasking](https://wikipedia.org/wiki/Computer_multitasking "wikipedia:Computer multitasking") on Wikipedia.

Retrieved from "<https://wiki.osdev.org/index.php?title=Multitasking_Systems&oldid=29341>"
