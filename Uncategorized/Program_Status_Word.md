---
title: "Program Status Word"
date: "15 October 2021, at 19:06."
---

The **PSW** (Program Status Word) describes the current configuration for the context. It control whenever [DAT](https://wiki.osdev.org/index.php?title=DAT&action=edit&redlink=1 "DAT (page does not exist)") is enabled or not, which allows virtual spaces. It also controls several flags such as the Wait state, Problem state, interrupt masking and other essential execution parameters.

While the 390 documentation lists the PSW in Most-Significant-Bit order, the PSW listed here will be in Least-Significant-Bit order for simplicity.

| Bits | Name |
| --- | --- |
| 0 | [Extended addressing mode](https://wiki.osdev.org/index.php?title=Extended_addressing_mode&action=edit&redlink=1 "Extended addressing mode (page does not exist)") (z/Arch only) |
| 1-7 | Reserved |
| 8 | Unknown (?) |
| 9 | Enable exception for Exponent Underflow |
| 10 | Enable exception for Decimal Overflow |
| 11 | Enable exception for Fixed Point Overflow |
| 12-13 | Condition code |
| 14-15 | Address space control |
| 16 | [Problem state](https://wiki.osdev.org/index.php?title=Problem_state&action=edit&redlink=1 "Problem state (page does not exist)") (1=Disables unprivileged instruction execution) |
| 17 | [Wait state](https://wiki.osdev.org/index.php?title=Wait_state&action=edit&redlink=1 "Wait state (page does not exist)") (Wait for interrupt) |
| 18 | [Machine Check Interrupt](../OS_Development_&_Theory/Interrupts/Interrupts.md "Interrupts") mask |
| 19 | 1=S390, 0=z/Arch |
| 20-23 | PSW Key for [complex memory protection](https://wiki.osdev.org/index.php?title=Complex_Memory_Protection&action=edit&redlink=1 "Complex Memory Protection (page does not exist)") |
| 24 | [External Interrupt](../OS_Development_&_Theory/Interrupts/Interrupts.md "Interrupts") mask |
| 25 | [Input/Output Interrupt](../OS_Development_&_Theory/Interrupts/Interrupts.md "Interrupts") mask |
| 26 | Enable [DAT](https://wiki.osdev.org/index.php?title=DAT&action=edit&redlink=1 "DAT (page does not exist)") |
| 27-29 | Reserved |
| 30 | [Enable program event recording](https://wiki.osdev.org/index.php?title=Program_Event_Recording&action=edit&redlink=1 "Program Event Recording (page does not exist)") |
| 31 | Reserved and must be 0 |

## Contents

* [1 Examples](Program_Status_Word.md)
  + [1.1 Structure (S390)](Program_Status_Word.md)
  + [1.2 Structure (z/Arch)](Program_Status_Word.md)
  + [1.3 Portable PSW declaration](Program_Status_Word.md)
  + [1.4 Service Interrupt handler](Program_Status_Word.md)
* [2 See also](Program_Status_Word.md)
  + [2.1 External links](Program_Status_Word.md)
  + [2.2 Source code](Program_Status_Word.md)

## Examples

### Structure (S390)

```
struct s390_psw {
    uint32_t flags;
    uint32_t address;
} __attribute__((packed, aligned(8)));
```

### Structure (z/Arch)

```
struct s390x_psw {
    uint32_t hi_flags;
    uint32_t lo_flags; /* It's all zero except for the MSB (in S/390 order) */
    uint32_t hi_address;
    uint32_t lo_address;
} __attribute__((packed, aligned(8)));
```

### Portable PSW declaration

```
/* Helper function to create a PSW adjusted to the current machine */
#if (MACHINE >= M_ZARCH)
#   define S390_PSW_DEFAULT_TYPE struct s390x_psw
#   define S390_PSW_DECL(name, address, flags)\
 S390_PSW_DEFAULT_TYPE name = {\
    (flags) | S390_PSW_AM64, S390_PSW_AM31, 0, (uint32_t)(address)\
}
#else
#   define S390_PSW_DEFAULT_TYPE struct s390_psw
#   define S390_PSW_DECL(name, address, flags)\
 S390_PSW_DEFAULT_TYPE name = {\
    (flags), (uint32_t)(address) + S390_PSW_DEFAULT_AMBIT\
}
#endif

const S390_PSW_DECL(
    wait_io_psw,
    0,
    S390_PSW_ENABLE_ARCHMODE | S390_PSW_ENABLE_MCI | S390_PSW_WAIT_STATE| S390_PSW_IO_INT | S390_PSW_DAT
);
```

### Service Interrupt handler

```
.globl s390_supervisor_call_handler_stub
s390_supervisor_call_handler_stub:
    stm %r0, %r15, S390_FLCGRSAV
    lm %r0, %r15, S390_FLCCRSAV

    larl %r15, int_stack_bottom
    brasl %r14, s390_supervisor_call_handler

    lm %r0, %r15, S390_FLCGRSAV
    lpsw S390_FLCSOPSW
```

## See also

### External links

* [Contains the structure of the PSW (in MSB order)](https://www.kernel.org/doc/html/v5.3/s390/debugging390.html)

### Source code

* [Example I/O PSWs (HLASM)](https://sourceforge.net/p/pdos/gitcode/ci/master/tree/pdpclib/sapsupa.asm#l720)
* [Handlers for different interrupts and exceptions (GAS)](https://github.com/udos-project/UDOS/blob/3f446f4117d78fddf181f1df2927a9437fb08035/kernel/s390/int_handler.S)

Retrieved from "<https://wiki.osdev.org/index.php?title=Program_Status_Word&oldid=26509>"
