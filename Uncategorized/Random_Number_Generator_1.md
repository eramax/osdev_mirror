---
title: "Talk:Random Number Generator"
date: "15 August 2014, at 15:52."
---

## Power Spectral Density of Linear feedback shift registers

For those concerned about even power spectral density (aka white noise), it should be noted that LFSRs tend to have a bias towards lower frequencies (similar to pink noise).

Here's a comparison of the frequency spectrum of glibc's rand() vs an LFSR:

![![Rand spectrum.png](../assets/images/400px-Rand_spectrum.png)](../File/Rand_spectrum.png)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:Random_Number_Generator&oldid=16614>"
