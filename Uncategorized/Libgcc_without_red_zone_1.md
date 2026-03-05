---
title: "Talk:Libgcc without red zone"
date: "23 October 2014, at 19:59."
---

## For a userland-less GCC, isn't this normally done with `CFLAGS_FOR_TARGET`?

Given that a `x86_64-pc-elf` GCC is mostly useless for userland programming (without -mno-red-zone), shouldn't it just be built with `CFLAGS_FOR_TARGET=-mno-red-zone`? See this gcc-help posting: [[1]](https://gcc.gnu.org/ml/gcc-help/2011-07/msg00158.html). Also, it'd be interesting to know how this is achieved in Linux, \*BSD, &c. kernels that are built with a conventional userland compiler and don't have (?) a special libgcc. --[User:Alexshpilkin](https://wiki.osdev.org/index.php?title=User:Alexshpilkin&action=edit&redlink=1 "User:Alexshpilkin (page does not exist)") (Forgot to sign message)

:   Thank's for bringing the topic up. I tried `CFLAGS_FOR_TARGET` (as that flag is documented by gcc) but it's silently ignored when building the `crtbegin` and `crtend` objects. Trust me with this. It took about three days to figure out a clean way to get the `-mno-redzone` to apply to these files. We also had lots of discussion on that topic in #osdev. --[Shirk](https://wiki.osdev.org/index.php?title=User:Shirk&action=edit&redlink=1 "User:Shirk (page does not exist)") 12:00, 23 October 2014 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Libgcc_without_red_zone&oldid=16964>"
