---
title: "Talk:Virtio"
date: "12 February 2019, at 11:07."
---

## K3achas' edit

The C spec only specifies a minimum range for data types like int, so the size of an int really is compiler- and machine-dependent. uint32\_t and similar types guarantee a specific size, are easier to understand (it's just as many bits wide as its name states) and, most importantly, my documentation for virtio uses derived types of these. So please, don't use int, long and byte to specify member lengths. If you disagree, feel free to reply. [no92](https://wiki.osdev.org/User:No92 "User:No92") 05:07, 12 February 2019 (CST)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Virtio&oldid=23364>"
