---
title: "Detecting Colour and Monochrome Monitors"
date: "9 July 2023, at 20:51."
---

Detecting whether a user has a colour or monochrome video card is a trivial task. The [BIOS](../Booting_&_Firmware/Firmware/BIOS.md "BIOS") [data segment](../OS_Development_&_Theory/Memory_Management/Memory_Map_(x86).md "Memory Map (x86)") has a value in it for this information. Below is a function (in ISO C) to retrieve this:

## The Function

```cpp
#include <stdint.h>

enum video_type
{
    VIDEO_TYPE_NONE = 0x00,
    VIDEO_TYPE_COLOUR = 0x20,
    VIDEO_TYPE_MONOCHROME = 0x30,
};

uint16_t detect_bios_area_hardware(void)
{
    const uint16_t* bda_detected_hardware_ptr = (const uint16_t*) 0x410;
    return *bda_detected_hardware_ptr;
}

enum video_type get_bios_area_video_type(void)
{
    return (enum video_type) (detect_bios_area_hardware() & 0x30);
}
```

Retrieved from "<https://wiki.osdev.org/index.php?title=Detecting_Colour_and_Monochrome_Monitors&oldid=28077>"
