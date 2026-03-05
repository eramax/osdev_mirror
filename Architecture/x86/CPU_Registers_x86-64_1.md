---
title: "Talk:CPU Registers x86-64"
date: "25 July 2016, at 12:30."
---

## Most of this page text was copied from [CPU Registers x86](CPU_Registers_x86.md "CPU Registers x86")

The registers in the x86\_64 architecture differ from the registers in the x86 architecture. If you know more about the x86\_64 architecture, please check the page.  
[Glauxosdever](https://wiki.osdev.org/index.php?title=User:Glauxosdever&action=edit&redlink=1 "User:Glauxosdever (page does not exist)") 05:22, 10 January 2016 (CST)

:   This page is correct. The registers are not execution-environment-specific tagged, but it is correct that x86-64 provides all these registers. You can't use a third of them in 32e-mode (64-bit mode) or with no effect.  
    However, I suggest renaming the page in "registers in long-mode" or something like that or deleting the x86-page. (Its fully covered here.)  
    [New16](https://wiki.osdev.org/User:New16 "User:New16") 17:14, 23 July 2016 (CDT)

:   :   I would suggest you reread the page fully. Long mode registers differ from protected mode registers (for example look at GDTR, IDTR - 64-bit versions are not even present in this page).  
        Also, no. The x86 page describes purely 32-bit registers. I'd suggest you don't delete that.  
        [Glauxosdever](https://wiki.osdev.org/index.php?title=User:Glauxosdever&action=edit&redlink=1 "User:Glauxosdever (page does not exist)") 07:16, 24 July 2016 (CDT)

:   :   :   Done. However, it was correct, but incomplete. This page was obviously created to cover ALL registers of the x86-64 architecture, including real-mode and protected-mode ([CPU Registers x86](CPU_Registers_x86.md "CPU Registers x86")) registers.  
            So that one must only differentiate in tables when the corresponding register was introduced. (Just a suggestion. And you said no. Got it.)  
             [New16](https://wiki.osdev.org/User:New16 "User:New16") 07:30, 25 July 2016 (CDT)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:CPU_Registers_x86-64&oldid=19600>"
