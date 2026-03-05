---
title: "Porting GCC to your OS"
date: "10 July 2023, at 20:22."
---

| Difficulty level |
| --- |
| [Difficulty 4.png](../../Uncategorized/Difficulty_4.png.md) Master |

|  |  |
| --- | --- |
| [This page is under construction!](../../Uncategorized/Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

* Read [GCC Cross-Compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler").
* Make a [OS Specific Toolchain](OS_Specific_Toolchain.md "OS Specific Toolchain").
* Read [Hosted GCC Cross-Compiler](Hosted_GCC_Cross-Compiler.md "Hosted GCC Cross-Compiler").
* Have a sufficient [C Library](../Languages/C_Library.md "C Library"). GCC is fairly portable and needs the C standard library, and some extensions from POSIX. It needs fork and exec, for instance, to run the assembler and linker. You will need a C++ standard library (such as libstdc++) as GCC is now written in [C++](../Languages/C++.md "C++").
* Cross-compile libgmp, libmpc, libmpfr and other dependencies with instructions in [Cross-Porting Software](../../Uncategorized/Cross-Porting_Software.md "Cross-Porting Software").
* Likewise cross-compile [Binutils](Binutils.md "Binutils") and [GCC](GCC.md "GCC"), but pass the special configure options --with-build-sysroot=/your/sysroot and --with-sysroot=/. The option --with-build-sysroot option uses that [sysroot](../../Uncategorized/Sysroot.md "Sysroot") for the duration of the build, but the final program does not remember it. --with-sysroot=/ should not be needed or should be set to the empty string, but some binutils/gcc versions are buggy and require it, which has the disadvantage the final toolchain might use //foo instead of /foo. You should *only* pass these options to the Binutils and GCC builds, some other packages also have a --with-sysroot option, but it instead means a libtool feature you should *not* use.
* Become self-hosting and complete [Bare Bones II](../../Misc_&_Community/Tutorials/Bare_Bones.md "Bare Bones"). Congratulations.

## See Also

* [Binutils](Binutils.md "Binutils")
* [Cross-Porting Software](../../Uncategorized/Cross-Porting_Software.md "Cross-Porting Software")
* [GCC](GCC.md "GCC")
* [GCC Cross-Compiler](GCC_Cross-Compiler.md "GCC Cross-Compiler")
* [Hosted GCC Cross-Compiler](Hosted_GCC_Cross-Compiler.md "Hosted GCC Cross-Compiler")
* [OS Specific Toolchain](OS_Specific_Toolchain.md "OS Specific Toolchain")
* [Sysroot](../../Uncategorized/Sysroot.md "Sysroot")

Retrieved from "<https://wiki.osdev.org/index.php?title=Porting_GCC_to_your_OS&oldid=28221>"
