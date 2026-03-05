---
title: "Smlrl"
date: "17 January 2026, at 16:50."
---

**The Smaller C Linker** (smlrl) comes with the [Smaller C](../Development_Tools_&_Languages/Languages/Smaller_C.md "Smaller C") compiler.

## Contents

* [1 About](#about)
  + [1.1 Advantages](#advantages)
  + [1.2 Disadvantages](#disadvantages)
* [2 See Also](#see-also)
  + [2.1 External](#external)

## About

### Advantages

* Free software (BSD 2-Clause License)
* Supported input formats: [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") (for both 16-bit and 32-bit code)
* Supported output formats: [COM](COM.md "COM"), [MZ](MZ.md "MZ"), [PE](../Development_Tools_&_Languages/Formats/PE.md "PE"), [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF"), [Mach-O](../Development_Tools_&_Languages/Formats/Mach-O.md "Mach-O"), [a.out](../Architecture/x86/A.out.md "A.out"), flat binary
* Can set the code address
* Supports .a (ELF) library files

### Disadvantages

* No 64-bit support
* Produces non-relocatable [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") and [MACH-O](../Development_Tools_&_Languages/Formats/MACH-O.md "MACH-O") for a given or default address (however, [PE](../Development_Tools_&_Languages/Formats/PE.md "PE") and [a.out](../Architecture/x86/A.out.md "A.out") are relocatable)
* May not work with ELF files produced by anything other than [NASM](NASM.md "NASM"), [YASM](YASM.md "YASM"), [FASM](FASM.md "FASM")
* Strips debugging information
* Can't create [shared libraries](Shared_library.md "Shared library")

## See Also

### External

* [Smaller C project](https://github.com/alexfru/SmallerC)
* [Smaller C documentation](https://github.com/alexfru/SmallerC/wiki)
* [Discuss Smaller C](https://hackaday.io/project/5569-smaller-c)

Retrieved from "<https://wiki.osdev.org/index.php?title=Smlrl&oldid=29900>"
