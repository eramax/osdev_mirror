---
title: "ATI Rage 128"
date: "26 September 2025, at 05:09."
---

|  |  |
| --- | --- |
| [This article is a stub!](Stub.png.md "This article is a stub!") This page or section is a [stub](Stubs.md "Category:Stubs"). You can help the wiki by *accurately* [contributing](https://wiki.osdev.org/index.php?title=ATI_Rage_128&action=edit) to it. |  |

The **ATI Rage 128** is a series of graphics cards from the late 1990s. It's noteworthy as a candidate for device driver development as the **Rage 128 Pro** is emulated in [QEMU](../Development_Tools_&_Languages/Debugging/QEMU.md "QEMU").

Models sharing this register programming interface include:

* ATI Rage 128 VR
* ATI Rage 128 GL
* ATI Rage 128 Pro
* ATI Rage 128 Ultra
* ATI Rage Fury MAXX

It has the usual three compatibility programming modes, which won't be discussed further here:

* VGA BIOS
* [VESA BIOS Extensions](VBE.md "VBE")
* [VGA Registers](../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware")

Apart from that, it has its own programming mode exposed on the PCI/AGP bus. This is what the rest of this article will focus on.

We will focus on the 2D framebuffer and 2D drawing engine.

## Contents

* [1 Getting a 2D Framebuffer](#getting-a-2d-framebuffer)
  + [1.1 Determining Mode Settings](#determining-mode-settings)
  + [1.2 CRTC Setup](#crtc-setup)
  + [1.3 Setting the Pixel Clock](#setting-the-pixel-clock)
  + [1.4 Enabling the CRTC](#enabling-the-crtc)
* [2 See Also](#see-also)
  + [2.1 Hardware Specifications](#hardware-specifications)
  + [2.2 Emulator and Driver Source](#emulator-and-driver-source)
  + [2.3 Other](#other)

## Getting a 2D Framebuffer

Prerequisites: PCI Bus Probing, knowledge of VGA signal timing.

Basically, you want to do the following things:

1. Detect the card via [PCI](../Hardware_&_Drivers/Bus/PCI.md "PCI") and read BAR0 (framebuffer memory) and BAR2 (memory mapped I/O). BAR1 can be ignored as it just provides a subset of BAR2.
2. (Optional) enable [AGP](../Hardware_&_Drivers/Bus/AGP.md "AGP") speed
3. If using paging, map the MMIO and framebuffer into accessible address space.
4. Determine the mode settings to use.
5. Enable the accelerator, turn off the CRTC and pixel clock.
6. Set the CRTC with VGA timings that will work.
7. Set the pixel clock settings (if using real hardware, QEMU doesn't care about the pixel clock).
8. Turn on CRTC and pixel clock.
9. Start drawing pixels

### Determining Mode Settings

See [[1]](http://www.tinyvga.com/vga-timing) and the [Video Signals And Timing](../Hardware_&_Drivers/Video/Video_Signals_And_Timing.md "Video Signals And Timing") page.

These timings are in pixels, and should be usable across different video adapters (as long as they are supported by the video card and the monitor, an exercise left to the reader). Video cards will be limited mostly by their maximum pixel clock and memory size.

```cpp
typedef struct {
    uint16 hRes;
    uint16 vRes;

    uint16 hFront;
    uint16 hSync;
    uint16 hBack;

    /// @brief Horizontal Sync Polarity. 1 is positive.
    bool hSyncPolarity;

    uint16 vFront;
    uint16 vSync;
    uint16 vBack;

    /// @brief Vertical sync polarity. 1 is positive.
    bool vSyncPolarity;

    /// @brief Pixel clock in Hz.
    uint32 pixelClock;

    /// @brief Number of bits per pixel.
    uint8 depth;
} VideoMode;

const VideoMode videoMode1024x768 = {
    1024, 768, 
    24, 136, 160, 0,
    3, 6, 29, 0,
    65000000, 32
};

const VideoMode videoMode640x480 = {
    640, 480,
    16, 96, 48, 0,
    10, 2, 33, 0,
    25175000, 32
};
```markdown
### CRTC Setup

First we determine a number of intermediate variables. For the Rage 128, most horizontal measurements are done in 'characters', blocks of 8 pixels.

```cpp
// Pick our video mode.
VideoMode mode = videoMode640x480;

uint32 hSyncStart = (mode.hRes + mode.hFront) / 8;
uint32 hSyncWidth = mode.hSync / 8;
uint32 hTotal = (mode.hRes + mode.hFront + mode.hSync + mode.hBack) / 8;
uint32 hEnd = (mode.hRes / 8) -1;

uint32 vSyncStart = (mode.vRes + mode.vFront);
uint32 vSyncWidth = mode.vSync;
uint32 vTotal = (mode.vRes + mode.vFront + mode.vSync + mode.vBack);
uint32 vEnd = (mode.vRes) -1;

uint8 hSyncPol = 1 - mode.hSyncPolarity;
uint8 vSyncPol = 1 - mode.vSyncPolarity;

uint32 depth = 0;

switch(mode.depth) {
    case 32:
        depth = 6;
        break;

    default:
        return ERROR;
}
```

Next we write these values to the CRTC registers. Note that the two sync pulse registers are ignored by QEMU, but are very much required by real hardware.

```cpp
regs[ATIRAGE128_REGOFFSET_CRTC_H_TOTAL_DISP] = hTotal | (hEnd << 16);
regs[ATIRAGE128_REGOFFSET_CRTC_V_TOTAL_DISP] = vTotal | (vEnd << 16);

regs[ATIRAGE128_REGOFFSET_CRTC_H_SYNC_STRT_WID] = (hSyncStart << 3) | (hSyncWidth << 16) | (hSyncPol << 23);   // QEMU does not use this register at all.

regs[ATIRAGE128_REGOFFSET_CRTC_V_SYNC_STRT_WID] = (vSyncStart) | (vSyncWidth << 16) | (vSyncPol << 23);        // QEMU deso not use this register at all.

// Number of characters the screen is wide.
regs[ATIRAGE128_REGOFFSET_CRTC_PITCH] = (mode.hRes) / 8;
```markdown
### Setting the Pixel Clock

TODO. The pixel clock is completely ignored by QEMU, only used by real hardware.

### Enabling the CRTC

```cpp
// Enable, 32bpp, extended.
regs[ATIRAGE128_REGOFFSET_CRTC_GEN_CTRL] = (depth << 8) | (1 << 24) | (1 << 25);
```

## See Also

### Hardware Specifications

* [Rage 128 GL/VR Register Reference Manual](http://www.bitsavers.org/components/ati/Rage_128/Rage_128_Reg_Ref_Guide.pdf)
* [Rage 128 Pro Register Reference Manual](http://www.bitsavers.org/components/ati/Rage_128/RRG-G04500-C_RAGE_128_PRO_Register_Reference_Guide_Rev_1.01_200001.pdf)

### Emulator and Driver Source

* [QEMU Emulator Soure Code](https://github.com/qemu/qemu/blob/master/hw/display/ati.c)
* [xFree86 Driver Source Code](https://gitlab.freedesktop.org/xorg/driver/xf86-video-r128)
* [Linux Kernel FBDev Source Code](https://github.com/torvalds/linux/blob/master/drivers/video/fbdev/aty/aty128fb.c)

### Other

* [Wikipedia Page - Useful overview of model range](https://en.wikipedia.org/wiki/ATI_Rage)
* [VGA Timing Reference](http://www.tinyvga.com/vga-timing)

Retrieved from "<https://wiki.osdev.org/index.php?title=ATI_Rage_128&oldid=29700>"
