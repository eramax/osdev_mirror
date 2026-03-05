---
title: "Busy loop"
date: "4 October 2023, at 11:58."
---

## Definition

A busy loop is a loop that continuously polls for an event. An alternative to this inefficient use of resources, for example, is to ask for an [interrupt](../OS_Development_&_Theory/Interrupts/Interrupt.md "Interrupt") or sleep until the event occurs.

## Use Cases

Busy loops, while expensive, can be used efficiently in some cases. You can implement a mutex like so, using a busy loop:

```cpp
int lock(mutex *mutex) {
    // Wait for the mutex to become free.
    while(mutex->in_use);
    mutex->in_use = 1;
    return 0;
}
```

Busy loops can also be used to poll hardware, although it is inefficient. This is sometimes the only option for some hardware that does not support interrupts (bless its heart).

Retrieved from "<https://wiki.osdev.org/index.php?title=Busy_loop&oldid=28366>"
