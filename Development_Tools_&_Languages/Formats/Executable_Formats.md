---
title: "Executable Formats"
date: "9 July 2023, at 04:33."
---

An executable format is the file format created by the compiler and linker, and that is then loaded into memory by the operating system's loader. The number of different executable file types is as many and varied as the number of different image and sound file formats. This page gives an introduction to the theory behind these formats.

## Contents

* [1 Definitions](#definitions)
* [2 See Also](#see-also)
  + [2.1 Articles](#articles)
  + [2.2 External Links](#external-links)

## Definitions

* TEXT is the actual executable code area,
* DATA is "initialized" data,
* BSS is "un-initialized" data.

The BSS (Block Started by Symbol) needn't to be present in an executable file. At load-time, the loader will still allocate memory for it and *wipes* this memory with zeros (this is assumed by C programs, for instance).

## See Also

### Articles

* [List of executable formats](Executable_Formats_2.md "Category:Executable Formats")

### External Links

* [Wotsit's Programmer's File Format Collection](http://www.wotsit.org/)
* The [Linkers and Loaders](http://www.iecc.com/linker/) online book...
* [Pierre's Library](http://perso.wanadoo.fr/pierrelib/exec_formats/index.html)

Retrieved from "<https://wiki.osdev.org/index.php?title=Executable_Formats&oldid=27885>"
