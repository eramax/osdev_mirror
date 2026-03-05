---
title: "Solar Assembler"
date: "10 July 2023, at 18:44."
---

|  |  |
| --- | --- |
| [This page is under construction!](Under_Construction.png.md "This page is under construction!") This page or section is a work in progress and may thus be incomplete. Its content may be changed in the near future. |  |

Solar Assembler (aka Sol\_Asm) is a multipass macro assembler written by Bogdan Ontanu. It supports HLL primitives, like procedures, structures/unions, .IF/.ENDIF, .WHILE/.ENDWHILE, .REPEAT/.UNTIL, etc. Sol\_Asm can produce binary files, PE executables (32/64-bit), COFF object files (32/64-bit), ELF object files (32/64-bit) and Mach-O object files (32-bit only).

## Contents

* [1 Sol\_Asm syntax](Solar_Assembler.md)
  + [1.1 Syntax comparison](Solar_Assembler.md)
* [2 Original features](Solar_Assembler.md)
  + [2.1 ENUMs](Solar_Assembler.md)
  + [2.2 Resource compiler](Solar_Assembler.md)
* [3 See Also](Solar_Assembler.md)
  + [3.1 External Links](Solar_Assembler.md)

## Sol\_Asm syntax

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=Solar_Assembler&action=edit) to it. |  |

### Syntax comparison

The syntax of Sol\_Asm is easy to learn and has similarities with the syntax of [TASM](TASM.md "TASM") or [MASM](MASM.md "MASM").
This table shows the differences between Sol\_Asm and other HLL assemblers:

|  | SOL\_ASM | [TASM](TASM.md "TASM") | [MASM](MASM.md "MASM") / [JWASM](JWASM.md "JWASM") | [FASM](FASM.md "FASM") with HLL macros |
| --- | --- | --- | --- | --- |
| Procedures | ``` PROC TestProc      USES eax, ebx      ARG Var1, Var2      LOCAL Var3       ... ENDP ``` [[1]](Solar_Assembler.md) | ``` TestProc PROC      USES eax, ebx      ARG Var1:DWORD, Var2:BYTE      LOCAL Var3:WORD       ... ENDP ``` | ``` TestProc PROC \      USES eax, ebx \      Var1:DWORD, Var2:BYTE      LOCAL Var3:WORD       ... TestProc ENDP ``` | ``` proc TestProc \      USES eax ebx \      Var1:DWORD, Var2:BYTE      LOCAL Var3:WORD       ... endp ``` |
| Structures | ``` STRUC StructTest     Var1     db ?     Var2     dw ?     Var3     dd ? ENDS ``` | ``` StructTest STRUC     Var1:    db ?     Var2:    dw ?     Var3:    dd ? ENDS ``` | ``` StructTest STRUC     Var1:    db ?     Var2:    dw ?     Var3:    dd ? StrucTTest ENDS ``` | ``` struct StructTest     Var1:    db ?     Var2:    dw ?     Var3:    dd ? ends ``` |
| Reserve non initialized data | ``` Buffer:    rb 256 ``` | ``` Buffer:    db 256 dup(?) ``` | ``` Buffer:    db 256 dup(?) ``` | ``` Buffer:    db 256 dup(?) or Buffer:    rb 256 ``` |
| I/O ports | ``` in   al, [92h] or   al, 02h out  [92h], al ``` | ``` in   al, 92h or   al, 02h out  92h, al ``` | ``` in   al, 92h or   al, 02h out  92h, al ``` | ``` in   al, 92h or   al, 02h out  92h, al ``` |
| .IF/.ENDIF | ``` .IF ( eax == 2 .or. ebx != 3 )     ; something... .ENDIF ``` | ``` .IF (eax == 2 or ebx != 3)     ; something... .ENDIF ``` | ``` .IF (eax == 2 or ebx != 3)     ; something... .ENDIF ``` | ``` .if (eax == 2 or ebx != 3)     ; something... .endif ``` |

## Original features

Sol\_Asm also implements some original features.

### ENUMs

It is possible to define some constants like C language with the ENUM keyword.
This little example will generate: TASK\_ZOMBIE equ 0, TASK\_READY equ 1, TASK\_RUNNING equ 2, etc.

```
ENUM TASK, 0, 4
    TASK_ZOMBIE
    TASK_READY
    TASK_RUNNING
    TASK_WAITING
    TASK_SLEEPING
ENDE
```

### Resource compiler

Sol\_Asm includes a small resource compiler. This little example will define a dialog box:

```
IDD_DIALOG1 equ 100
IDD_BUTTON1 equ 101

IDD_DIALOG1 DIALOGEX 10, 10, 320, 240
CAPTION "Hello!"
STYLE 0x10CF0000

BEGIN
    CONTROL "Hello", IDC_BUTTON1, "Button", 0x50010000, 10, 10, 50, 24, 0x00000000
END
```

* [↑](Solar_Assembler.md)  by default, arguments and locals are always dwords.

## See Also

### External Links

* [Solar Assembler homepage](http://www.oby.ro/sol_asm/index.html)
* [Solar Assembler Reference Manual](http://www.oby.ro/sol_asm/docs/sol_asm_manual.htm)

Retrieved from "<https://wiki.osdev.org/index.php?title=Solar_Assembler&oldid=28205>"
