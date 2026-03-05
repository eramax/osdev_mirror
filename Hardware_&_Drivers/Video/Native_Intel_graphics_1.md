---
title: "Talk:Native Intel graphics"
date: "30 August 2025, at 19:58."
---

## DPLL formulae

Are they correct? The mismatching formulae for the clock frequency (`DPLL = (reference frequency * (5 * (M1 - 2) + (M2 - 2)) / N) / (P1 * P2)` and `DPLL = (reference frequency * (5 * (M1 + 2) + (M2 + 2)) / (N + 2)) / (P1 * P2)`) are understandable as it's just mismatched definitions between this page and the Intel documentation.

But, the tables of ranges remain unclear. Those definitely don't match (e.g. this page says N can be 1-4 yet it's 3-8 in the doc). Hell, I can't figure out if it's `M1 < M2` or `M1 > M2`.

[Mid](https://wiki.osdev.org/index.php?title=User:Mid&action=edit&redlink=1 "User:Mid (page does not exist)") ([talk](https://wiki.osdev.org/index.php?title=User_talk:Mid&action=edit&redlink=1 "User talk:Mid (page does not exist)")) 19:58, 30 August 2025 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Native_Intel_graphics&oldid=29634>"
