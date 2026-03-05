---
title: "PNP Calls In Protected Mode"
date: "9 July 2023, at 04:11."
---

|  |  |
| --- | --- |
| [This article is a stub!](../../Uncategorized/Stub.png.md "This article is a stub!") This page or section is a [stub](../../Uncategorized/Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=PNP_Calls_In_Protected_Mode&action=edit) to it. |  |

Yes, just like PCI bios32 calls you can do PNP calls in [pmode](Protected_Mode.md "Protected Mode").

Once you have the [BIOS32](../../Booting_&_Firmware/Firmware/BIOS32.md "BIOS32") service directory (see PCI example routine) you can call it with the PNP Auto Config magic. Note the Inline Assembly again for registers interfacing.

```cpp
 void bios32_scan_pnp_entry(void)
 {
    uint32_t cseg_size, offset, base_addr;
 
    /* call the BIOS32 BSD for the PCI address
       BSD calls terminate in RETF not RET */
 
    /* eax is loaded with "$ACF" magic */
    asm("movl	$0x46434124, %%eax\n"
        "lcall _bios32_call\n"
        : "=c" (cseg_size),
          "=d" (offset),
          "=b" (base_addr)
        :
        : "eax", "ebx", "ecx", "edx", "ebp", "memory" );
 
    /* setup two new selectors of pnp_code32, pnp_data32, etc. */
 }
```

Once you have determined that PNP BIOS calls exist for pmode applications, you can call the PCI v2.0c+ calls (see INT 0x1A, function 0xB400 to 0xB407 in [RalfBrown's INT List](http://www.ctyme.com/intr/int-1a.htm)).

Note, not many BIOS seem to support PNP Bios32 calls, so you may have to resort to using pmode16 calls directly to the PNP bios (requiring a 286 TSS).

Retrieved from "<https://wiki.osdev.org/index.php?title=PNP_Calls_In_Protected_Mode&oldid=27872>"
