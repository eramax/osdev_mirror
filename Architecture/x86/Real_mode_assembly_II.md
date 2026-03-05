---
title: "Real mode assembly II"
date: "9 July 2023, at 04:00."
---

|  |
| --- |
| This page or section refers to its readers or editors using *I*, *my*, *we* or *us*. It should be [edited](https://wiki.osdev.org/index.php?title=Real_mode_assembly_II&action=edit) to be in an encyclopedic tone. |

| Difficulty level |
| --- |
| ![Difficulty 1.png](../../assets/images/Difficulty_1.png) Beginner |

|  |
| --- |
| **WARNING:** Please see the [Real Mode OS Warning](Real_Mode_OS_Warning.md "Real Mode OS Warning") page before continuing. |

*In this second installment of the [real mode assembly bare bones](../../Misc_&_Community/Tutorials/Real_mode_assembly_bare_bones.md "Real mode assembly bare bones") series we will cover hex functions and NASM directives and their usefulness.*

## Contents

* [1 Hexadecimal to ASCII](#hexadecimal-to-ascii)
  + [1.1 The code](#the-code)
* [2 NASM: Lord of Open-Source Assemblers](#nasm-lord-of-open-source-assemblers)
* [3 Continuing on](#continuing-on)

## Hexadecimal to ASCII

This is where things get fun. We're going to convert a value in al to two characters and print them out. The following code snippet from <http://www.df.lth.se/~john_e/gems/gem003a.html> shows how to convert the low nybble of al to an ASCII character.

```asm
 cmp al,10
 sbb al,69h
 das
```

Simple, but doesn't do that much. After all, it only converts the low nybble and can do weird things occasionally. So we need to shift (and rotate for the low nybble). Here's how I do it:

```asm
 shr al,4        ; Shift right four places to put upper nybble in lower spot
 cmp al,10
 sbb al,69h
 das
 
 mov ah,0Eh   ; Print out upper nybble
 int 10h
```

Sure, it works, but it's only printing out the upper nybble and the low nybble disappears! Oh noes! So we have to store a copy of al in a variable first:

```asm
 mov [.temp],al
```

And restore it after to do the second:

```asm
 mov al,[.temp]
```

Now we rotate and shift to do the conversion for the low nybble:

```asm
 ror al,4
 shr al,4
 cmp al,10
 sbb al,69h
 das
 
 mov ah,0Eh
 int 10h
```markdown
### The code

Now put that all together:

```asm
 print_hex_byte: 
   mov [.temp],al
   shr al,4
   cmp al,10
   sbb al,69h
   das
 
   mov ah,0Eh
   int 10h
 
   mov al,[.temp]
   ror al,4
   shr al,4
   cmp al,10
   sbb al,69h
   das
 
   mov ah,0Eh
   int 10h
 
   ret
 
 .temp db 0
```bash
And that function is now callable! Using what you've learned, you can also write **your own** call to print all of ax and not just al. Try it, it's not that hard!

## NASM: Lord of Open-Source Assemblers

[NASM](../../Uncategorized/NASM.md "NASM") has some great macro abilities, including automating tasks such as writing your db statements for you. Simple, multi-line macros go something like this:

```
 %macro name operands
    ; code code code
 %endmacro
```

You can use %1, %2, etc. to represent the contents of arguments passed to your macro. You can even emulate BASIC statements with macros, like discussed [here](../../Uncategorized/Printing_to_the_screen_without_a_db.md "Printing to the screen without a db").

Even simpler macros are the single-line macros, or %define statements. They create assemble-time statements to be inserted, but they are more like constants than functions.

```asm
 %define D_SIGNATURE 0xCAFEF00D
 %define D_INFO 0x29A3B83D
 
 push D_SIGNATURE
 push D_INFO
 jmp 0x2000:0
```cpp
Now, that's just example code, it could mean anything, but it depends on what's at 0x2000:0, of course. But the principle is the same, %define is used to create constants and the like.

NASM's macro features are discussed in a lot more detail in the manual: <http://www.nasm.us/doc/nasmdoc4.html>

## Continuing on

This tutorial was more of a theory lesson and less of a water pipe spitting out gushes of source code. Future tutorials will have more application, but less copy-and-paste code.

Have fun developing your OS!

```
<- Real mode assembly I  |  Real mode assembly III ->
```

Retrieved from "<https://wiki.osdev.org/index.php?title=Real_mode_assembly_II&oldid=27867>"
