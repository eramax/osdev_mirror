---
title: "NASM"
date: "5 September 2025, at 13:36."
---

The **Netwide Assembler (NASM)** is a popular assembler for the x86/x64 architecture. NASM is open source software and is freely available from [their official website](http://www.nasm.us).

NASM is available for many operating systems, including (but not limited to) Windows, GNU/Linux, BSD and Solaris. Because it is Open Source, NASM can be made to run on pretty much any operating system, and is a common choice for a first port to a hobby OS.

## Contents

* [1 Comparison to GAS](NASM.md)
* [2 Tips](#tips)
* [3 See also](#see-also)
  + [3.1 Articles](#articles)
  + [3.2 External Links](#external-links)

## Comparison to [GAS](GAS.md "GAS")

Those preferring it over gas claim its easy syntax and powerful macro capabilities are a plus. On the other hand, other users claim gas is better integrated into the GNU Compiler Collection ([GCC](../Development_Tools_&_Languages/Toolchain/GCC.md "GCC")) and has more cross-platform capabilities. Similar to editor and browser discussions, this is likely to remain an unresolved debate.

## Tips

* Use "-w+orphan-labels". Often, labels without colons were not really intended to be labels, and are actually misspellings or typos. This flag will cause NASM to warn you if there are labels without colons.
* Explicitly define your sections. While NASM defaults to .text, it doesn't put labels declared as globals in .text correctly, unless the label is preceded by a section directive at some point.

## See also

* [Critique of NASM from a TASM user](https://wiki.osdev.org/User:Johnburger/NASMCritique "User:Johnburger/NASMCritique")

### Articles

* [Tool Comparison](Tool_Comparison.md "Tool Comparison")
* [GAS](GAS.md "GAS")
* [Assembly](../Development_Tools_&_Languages/Languages/Assembly.md "Assembly")

### External Links

* [NASM home page](http://www.nasm.us)
* [NASM manual](http://www.nasm.us/docs.php)
* [x86 NASM tutorial](http://www.drpaulcarter.com/pcasm/)
* [Assembly Language Step-by-Step: Programming with Linux](http://www.duntemann.com/assembly.html), a book about learning Assembly language using NASM
* The [NASMX project](https://sourceforge.net/projects/nasmx/) (formerly NASM32) is a collection of macros, include files and examples that are meant to accelerate NASM programming; including helpers to begin developing 32-bit and 64-bit Windows, Linux and XBox applications.

Retrieved from "<https://wiki.osdev.org/index.php?title=NASM&oldid=29642>"
