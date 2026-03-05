---
title: "Talk:Game port"
date: "7 July 2022, at 14:25."
---

## Disabling Interrupts

asm volatile ("cli") may be reordered by the compiler as part of optimization. It should be changed to

```
asm volatile ("cli":::"memory")
```

[Tree5678](https://wiki.osdev.org/index.php?title=User:Tree5678&action=edit&redlink=1 "User:Tree5678 (page does not exist)") 09:25, 7 July 2022 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Game_port&oldid=27212>"
