---
title: "Video Signals And Timing"
date: "14 May 2015, at 06:26."
---

|  |  |
| --- | --- |
| **WARNING: Improperly changing CRTC or hardware settings can be harmful to the video card and attached monitor.** Configuring graphics hardware may be a rewarding process, and many have achieved their goals with success and have even tampered with them well beyond their original specifications. Fact remains that there are *several* known instances of monitors - CRT and LCD alike - burning out after being fed poor data. Similarly, the video card might lack similar safeguards against accidental misconfiguration.  **DISCLAIMER: The information provided might not be accurate, and using it is to be done entirely at your own risk**. There have not been any reported mishaps in the entire history of OSDev.org, but in the odd chance you break something, we are [not responsible](../../Uncategorized/Copyrights.md "OSDev Wiki:Copyrights"). |  |

To make the video card and monitor independent of each other, there is a standard in communication. This page describes the technical parts of that link with the necessary information to program a video card and have it render properly on the attached screen.

## Contents

* [1 Display Signal](Video_Signals_And_Timing.md)
* [2 Display Composition](Video_Signals_And_Timing.md)
* [3 Frequencies](Video_Signals_And_Timing.md)
* [4 General Timing Formula](Video_Signals_And_Timing.md)
  + [4.1 Common parts of the GTF formulas](Video_Signals_And_Timing.md)
  + [4.2 GTF Using resolution and refresh rate](Video_Signals_And_Timing.md)
  + [4.3 GTF Using resolution and pixel clock](Video_Signals_And_Timing.md)
  + [4.4 GTF Using resolution and horizontal frequency](Video_Signals_And_Timing.md)
  + [4.5 Variable reference](Video_Signals_And_Timing.md)
    - [4.5.1 Hardware properties](Video_Signals_And_Timing.md)
  + [4.6 = Video mode inputs](Video_Signals_And_Timing.md)
    - [4.6.1 Outputs](Video_Signals_And_Timing.md)
    - [4.6.2 Intermediates](Video_Signals_And_Timing.md)
  + [4.7 Brendan's Sidenotes](Video_Signals_And_Timing.md)
* [5 See Also](Video_Signals_And_Timing.md)
  + [5.1 Forum](Video_Signals_And_Timing.md)
  + [5.2 External Links](Video_Signals_And_Timing.md)

## Display Signal

There are 15 pins in a standard VGA Cable. When your video card sends its video data to the monitor, it uses 5 data channels:

* Analog Red
* Analog Green
* Analog Blue
* Horizontal Sync
* Vertical Sync

The screen is built up scanline by scanline, by sending the appropriate RGB values over the connection. However, only having a stream of colours will not tell you which part of the stream belongs to the top-left-pixel on the screen. To solve this they added two more signals: the horizontal sync which pulses when a horizontal line is done, and the vertical sync, which pulses when all rows have been completed. Thus, each frame corresponds to a single vertical synchronisation pulse. Since each frame has the same amount of pixels, the time between consecutive pulses is a constant. The monitor times the frequency of the pulses, then based on that it knows at what time the color data should be sent to what position on the screen.

The system is however not that simple. The first monitors were CRTs, which used magnetic fields to project electron beams onto a phosphoric layer, making them visible for a short period of time. The magnetic fields of a CRT had some inertia - they couldn't be set from a random location to another random location in the time available for one pixel. Hence the video signal has to have some gaps to cope with the time a monitor needs to alter the magnetic fields and point the electron beam back to the other side of the screen. In the meantime there could be no color signal, or you might have gotten stripes on the screen.

CRTs have improved a lot since then, and are now being superseded by the highly intelligent LCD display. The standard for signaling hasn't changed since. Since the original standard was made for CRTs, the rest of the document will implicitly assume an (old) CRT. LCD displays basically decode a CRT signal and then restructure it to fit their own screen grid under analog signaling methods. Similarly, in many other references you will see that the display unit of a video card is referred to as the "CRTC" or "CRT Controller"

## Display Composition

All frames of a video signal have a specific layout, and video cards have a semi-standard way of thinking about these signals. Basically, you will have to provide the video card with enough information to be able to derive all sizes present in the following diagram. [VGA Hardware](../Other_Hardware/VGA_Hardware.md "VGA Hardware") explains how you can give these sizes to a VGA compatible. For other hardware, you should check your card's documentation on how these values are stored within them.

[![VGA crtc.gif](../../assets/images/VGA_crtc.gif)](File/VGA_crtc.gif)

Both horizontally and vertically, there are 6 states, and hence, 6 sizes. Each size is in pixels. Most of the emitted data is part of the active display, the area of x resolution \* y resolution pixels. Each of the cuts are where:

* active display goes into overscan
* where overscan goes into blanking
* where blanking gets the synchronization line changed
* where the sync is restored to its original value
* where the blanking goes back into overscan
* where the overscan goes into active display, where the scanline or frame is completed and the next one is started.

Video cards usually gives you the following registers to program (both horizontally and vertically)

* Resolution (pixel size of active display)
* Total (total number of 'pixels' in a single run)
* Blanking start and end (or start and size) - marks the location of the blanking. The are that is neither blanking nor active display becomes the overscan area.
* Sync start and end (or start and size) - marks the location of the synchronization pulse

## Frequencies

When you increase the resolution, you will need to send more pixels to the display. If you would keep sending pixels at the same rate, the time to transmit one frame will go up, and consequently the amount of frames in a certain timespan will go down. Since a CRT displayed pixel only gives light for a short time before running out of energy, it needs to be repeatedly refreshed. If this is done fast enough (at about 60Hz, 60 times a second) the screen appears almost constant to the human eye. This improves further when the refresh rate goes up to a point where it doesn't matter to the human eye. However when it drops too much, the screen starts appearing flashing, causing headaches to the user. Hence, we need to keep the frequency at at least 60Hz for user's sanity, and below some other rate dictated by the monitor's capabilities. To make a full frame of pixels fit within one sixtieth of a second, we will have to adjust the speed at which these pixels are transmitted. This speed is called the pixel clock, or dot clock. For example, a VGA's dot clock is either 25MHz or 28MHz, corresponding to 25 million pixels per second or 28 million pixels per second, the latter one being only just enough to display a resolution of 720x480 at 60Hz (recall that the active display is only a part of the frame). Most higher resolution video can therefore use a wide range of dot clocks, well above 25MHz, with the current range allowing enough bandwith to easily exceed 1600x1200 at a 100Hz.

While the resolution is limited by the video card, In most non-VGA scenario's, it is the monitor that can not handle the speed of the signal. The monitor has a allowed vertical frequency (the amount of frames per second, usually listed in Hz), and horizontal frequency (listed in KHz). Some CRTs are fixed frequency, only allowing certain frequencies to be used both horizontally and vertically. Old VGA displays are infamous for burning out when you feed them a signal that doesn't exactly match these rates. While modern CRTs are mostly protected from bad signaling, you must know that you can break hardware in this fashion, and that you need to be careful.

## General Timing Formula

In order to cope with all the CRT antiquities, VESA has produced a set of equations that allows you to compute the various display settings you need, given the desired resolution. There are three separate sets of formulas: One to compute all settings from resolution and desired refresh rate, one taking resolution and horizontal frequency, and one taking resolution and dot clock.

Normally before setting a mode you would do the following:

* Compute the horizontal refresh rate and pixel clock from resolution and frequency
* Check the video card for the nearest pixel clock it can give you
* Compute all settings given the resolution and pixel clock.
* Check if the horizontal and vertical frequencies are within the monitor's allowed range.

If the frequencies happen to be out of range, you will have to adjust the refresh rate and or resolution. Since the refresh rate can go down a bit without giving issues, that's usually the first choice to fix. Hence:

* Clamp the horizontal frequency to its limit
* Compute pixel clock and vertical frequency from resolution and the new horizontal frequency
* Select the appropriate pixel clock the video card has (making sure you are rounding away from the limit, so round down if you use the maximum horizontal frequency)
* Compute the horizontal and vertical frequency given the new dot clock
* Check if the frequencies are within range.

The horizontal frequency should now be correct, you can decide whether or not to allow the new mode because the vertical rate has dropped below an acceptable rate, and you can inform the user that the mode is not supported.

The formula's provided by VESA use various scales of constants. Brendan's working on changing the scales to units. Right now, the scale space is still unknown.

### Common parts of the GTF formulas

[H\_PIXELS\_RND](Video_Signals_And_Timing.md) = ( *ROUND* ( [H\_PIXELS](Video_Signals_And_Timing.md) / [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)

**if** ( [INTERLACE\_REQUIRED](Video_Signals_And_Timing.md) == **true** )   
{

:   [V\_LINES\_RND](Video_Signals_And_Timing.md) = *ROUND* ( [V\_LINES](Video_Signals_And_Timing.md) / 2 )
:   [V\_FIELD\_RATE\_REQUIRED](Video_Signals_And_Timing.md) = [REFRESH\_RATE\_REQUIRED](Video_Signals_And_Timing.md) \* 2
:   [INTERLACE](Video_Signals_And_Timing.md) = 0.5

} **else** {

:   [V\_LINES\_RND](Video_Signals_And_Timing.md) = *ROUND* ( [V\_LINES](Video_Signals_And_Timing.md)) )
:   [V\_FIELD\_RATE\_REQUIRED](Video_Signals_And_Timing.md) = [REFRESH\_RATE\_REQUIRED](Video_Signals_And_Timing.md)
:   [INTERLACE](Video_Signals_And_Timing.md) = 0

}

**if** ( [#MARGINS\_REQUIRED](Video_Signals_And_Timing.md) == **true** ) {

:   [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) = *ROUND* ( [MARGIN\_PERCENT](Video_Signals_And_Timing.md) / 100 \* [V\_LINES\_RND](Video_Signals_And_Timing.md) )
:   [BOTTOM\_MARGIN\_LINES](Video_Signals_And_Timing.md) = *ROUND* ( [MARGIN\_PERCENT](Video_Signals_And_Timing.md) / 100 \* [V\_LINES\_RND](Video_Signals_And_Timing.md) )
:   [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) = ( *ROUND* ( [H\_PIXELS\_RND](Video_Signals_And_Timing.md) \* [MARGIN\_PERCENT](Video_Signals_And_Timing.md) / 100 / [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)
:   [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) = ( *ROUND* ( [H\_PIXELS\_RND](Video_Signals_And_Timing.md) \* [MARGIN\_PERCENT](Video_Signals_And_Timing.md) / 100 / [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)

} **else** {

:   [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) = 0
:   [BOTTOM\_MARGIN\_LINES](Video_Signals_And_Timing.md) = 0
:   [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) = 0
:   [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) = 0

}

**/\* use one of the GTF equations here \*/**

[V\_FRONT\_PORCH](Video_Signals_And_Timing.md) = [MIN\_PORCH\_RND](Video_Signals_And_Timing.md) + [INTERLACE](Video_Signals_And_Timing.md)  
[H\_SYNC](Video_Signals_And_Timing.md) = ( *ROUND* ( [H\_SYNC\_PERCENT](Video_Signals_And_Timing.md) / 100 \* [H\_TOTAL](Video_Signals_And_Timing.md) / [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)  
[H\_FRONT\_PORCH](Video_Signals_And_Timing.md) = [H\_TOTAL](Video_Signals_And_Timing.md) / 2 - [H\_SYNC](Video_Signals_And_Timing.md)  
[H\_BACK\_PORCH](Video_Signals_And_Timing.md) = [H\_FRONT\_PORCH](Video_Signals_And_Timing.md) + [H\_SYNC](Video_Signals_And_Timing.md)

### GTF Using resolution and refresh rate

[H\_PERIOD\_ESTIMATE](Video_Signals_And_Timing.md) = ( 1 / [V\_FIELD\_RATE\_REQUIRED](Video_Signals_And_Timing.md) - [MIN\_V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) / 1000000 )

:   / ( [V\_LINES\_RND](Video_Signals_And_Timing.md) + 2 \* [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [MIN\_PORCH\_RND](Video_Signals_And_Timing.md) + [INTERLACE](Video_Signals_And_Timing.md) ) \* 1000000

[V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) = *ROUND* ( [MIN\_V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) / [H\_PERIOD\_ESTIMATE](Video_Signals_And_Timing.md) )

[V\_BACK\_PORCH](Video_Signals_And_Timing.md) = [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) - [V\_SYNC\_RND](Video_Signals_And_Timing.md)

[TOTAL\_V\_LINES](Video_Signals_And_Timing.md) = [V\_LINES\_RND](Video_Signals_And_Timing.md) +

:   [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [BOTTOM\_MARGIN\_LINES](Video_Signals_And_Timing.md) +
:   [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) + [INTERLACE](Video_Signals_And_Timing.md) + [MIN\_PORCH\_RND](Video_Signals_And_Timing.md)

[V\_FIELD\_RATE\_ESTIMATE](Video_Signals_And_Timing.md) = 1000000 / [H\_PERIOD\_ESTIMATE](Video_Signals_And_Timing.md) / [TOTAL\_V\_LINES](Video_Signals_And_Timing.md)

[H\_PERIOD](Video_Signals_And_Timing.md) = [H\_PERIOD\_ESTIMATE](Video_Signals_And_Timing.md) \* [V\_FIELD\_RATE\_ESTIMATE](Video_Signals_And_Timing.md) / [V\_FIELD\_RATE\_REQUIRED](Video_Signals_And_Timing.md)

[V\_FIELD\_RATE](Video_Signals_And_Timing.md) = 1000000 / [H\_PERIOD](Video_Signals_And_Timing.md) / [TOTAL\_V\_LINES](Video_Signals_And_Timing.md)

**if** ( [INTERLACE\_REQUIRED](Video_Signals_And_Timing.md) == **true** ) {

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md) / 2

} **else** {

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md)

}

[TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) = [H\_PIXELS\_RND](Video_Signals_And_Timing.md) + [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) + [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md)

[IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) = [C\_PRIME](Video_Signals_And_Timing.md) - [M\_PRIME](Video_Signals_And_Timing.md) \* [H\_PERIOD](Video_Signals_And_Timing.md) / 1000

[H\_BLANK\_PIXELS](Video_Signals_And_Timing.md) = ( *ROUND* (

:   :   ( [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) \* [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) / ( 100 - [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) ) / ( 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) )
:   ) ) \* 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)

[H\_TOTAL](Video_Signals_And_Timing.md) = [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) + [H\_BLANK\_PIXELS](Video_Signals_And_Timing.md)

[PIXEL\_FREQ](Video_Signals_And_Timing.md) = [H\_TOTAL](Video_Signals_And_Timing.md) / [H\_PERIOD](Video_Signals_And_Timing.md) \* 1000000

[H\_FREQ](Video_Signals_And_Timing.md) = 1 / [H\_PERIOD](Video_Signals_And_Timing.md)

### GTF Using resolution and pixel clock

[PIXEL\_FREQ](Video_Signals_And_Timing.md) = [PIXEL\_FREQ\_REQUIRED](Video_Signals_And_Timing.md)  
[TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) = [H\_PIXELS\_RND](Video_Signals_And_Timing.md) + [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) + [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md)

[IDEAL\_H\_PERIOD](Video_Signals_And_Timing.md) = ( ( [C\_PRIME](Video_Signals_And_Timing.md) - 100 ) + ( *SQRT* ( ( ( 100 - [C\_PRIME](Video_Signals_And_Timing.md) ) ^ 2 ) +

:   ( 0.4 \* [M\_PRIME](Video_Signals_And_Timing.md) \* ( [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) + [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) + [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) ) / [PIXEL\_FREQ](Video_Signals_And_Timing.md) / 1000000 ) ) )
:   ) ) / 2 / [M\_PRIME](Video_Signals_And_Timing.md) \* 1000

[IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) = [C\_PRIME](Video_Signals_And_Timing.md) - ( [#M\_PRIME](Video_Signals_And_Timing.md) \* [IDEAL\_H\_PERIOD](Video_Signals_And_Timing.md) / 1000 )

[H\_BLANK\_PIXELS](Video_Signals_And_Timing.md) = ( *ROUND* ( [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) \* [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) / ( 100 - [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) ) / ( 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) ) \* 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)

[H\_TOTAL](Video_Signals_And_Timing.md) = [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) + [H\_BLANK\_PIXELS](Video_Signals_And_Timing.md)  
[H\_FREQ](Video_Signals_And_Timing.md) = [PIXEL\_FREQ](Video_Signals_And_Timing.md) / [H\_TOTAL](Video_Signals_And_Timing.md)  
[H\_PERIOD](Video_Signals_And_Timing.md) = 1 / [H\_FREQ](Video_Signals_And_Timing.md)  
[V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) = *ROUND* ( [MIN\_V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) \* [H\_FREQ](Video_Signals_And_Timing.md) / 1000000 )  
[V\_BACK\_PORCH](Video_Signals_And_Timing.md) = [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) - [V\_SYNC\_RND](Video_Signals_And_Timing.md)  
[TOTAL\_V\_LINES](Video_Signals_And_Timing.md) = [V\_LINES\_RND](Video_Signals_And_Timing.md) + [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [BOTTOM\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [INTERLACE](Video_Signals_And_Timing.md) + [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) + [MIN\_PORCH\_RND](Video_Signals_And_Timing.md)  
[V\_FIELD\_RATE](Video_Signals_And_Timing.md) = [H\_FREQ](Video_Signals_And_Timing.md) / [TOTAL\_V\_LINES](Video_Signals_And_Timing.md)

**if** ( [INTERLACE\_REQUIRED](Video_Signals_And_Timing.md) == **true**)
{

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md) / 2

} **else** {

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md)

}

### GTF Using resolution and horizontal frequency

[H\_FREQ](Video_Signals_And_Timing.md) = [H\_FREQ\_REQUIRED](Video_Signals_And_Timing.md)  
[V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) = *ROUND* ( [MIN\_V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) \* [H\_FREQ](Video_Signals_And_Timing.md) / 1000000 )  
[V\_BACK\_PORCH](Video_Signals_And_Timing.md) = [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) - [V\_SYNC\_RND](Video_Signals_And_Timing.md)  
[TOTAL\_V\_LINES](Video_Signals_And_Timing.md) = [V\_LINES\_RND](Video_Signals_And_Timing.md) + [TOP\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [BOTTOM\_MARGIN\_LINES](Video_Signals_And_Timing.md) + [INTERLACE](Video_Signals_And_Timing.md) + [V\_SYNC\_AND\_BACK\_PORCH](Video_Signals_And_Timing.md) + [MIN\_PORCH\_RND](Video_Signals_And_Timing.md)  
[V\_FIELD\_RATE](Video_Signals_And_Timing.md) = [H\_FREQ](Video_Signals_And_Timing.md) / [TOTAL\_V\_LINES](Video_Signals_And_Timing.md)

**if** ( [INTERLACE\_REQUIRED](Video_Signals_And_Timing.md) == **true**)   
{

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md) / 2

} **else** {

:   [V\_FRAME\_RATE](Video_Signals_And_Timing.md) = [V\_FIELD\_RATE](Video_Signals_And_Timing.md)

}

[TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) = [H\_PIXELS\_RND](Video_Signals_And_Timing.md) + [RIGHT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md) + [LEFT\_MARGIN\_PIXELS](Video_Signals_And_Timing.md)  
[IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) = [C\_PRIME](Video_Signals_And_Timing.md) - ( [M\_PRIME](Video_Signals_And_Timing.md) / [H\_FREQ](Video_Signals_And_Timing.md) )  
[H\_BLANK\_PIXELS](Video_Signals_And_Timing.md) = ( *ROUND* ( [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) \* [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) / ( 100 - [IDEAL\_DUTY\_CYCLE](Video_Signals_And_Timing.md) ) / ( 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md) ) ) ) \* 2 \* [CELL\_GRAN\_RND](Video_Signals_And_Timing.md)  
[H\_TOTAL](Video_Signals_And_Timing.md) = [TOTAL\_ACTIVE\_PIXELS](Video_Signals_And_Timing.md) + [H\_BLANK\_PIXELS](Video_Signals_And_Timing.md)  
[H\_PERIOD](Video_Signals_And_Timing.md) = 1 / [H\_FREQ](Video_Signals_And_Timing.md)  
[PIXEL\_FREQ](Video_Signals_And_Timing.md) = [H\_TOTAL](Video_Signals_And_Timing.md) \* [H\_FREQ](Video_Signals_And_Timing.md)

### Variable reference

These are the variables used in the equations above:

#### Hardware properties

These are constant for a given monitor. They describe the capabilities and limitations of a CRT.

**C\_PRIME**

:   Defaults to 40, the actual value can be computed from EDID data.

**M\_PRIME**

:   Defaults to 600, the actual value can be computed from EDID data.

**CELL\_GRAN\_RND**

:   Cell granularity - the amount of pixels the timings should be aligned to. For example, a VGA uses horizontal timings in multiples of the character clock, each character being 8 (graphics and some text modes) or 9 (most text modes) pixels wide. For a VGA graphics mode, you'll want to supply 8 here because of that. Depending on your specific hardware, the common values are either 8 or 1.

**MIN\_PORCH\_RND**

:   Usually 1. Probably used to force at least one unit of blanking around the sync period in order to not confuse graphics hardware that can not handle an absence of blanking around the synchronisation pulse.

**MIN\_V\_SYNC\_AND\_BACK\_PORCH**

:   The time in microseconds the monitor needs to detect the vertical synchronisation signal and subsequently retrace to the top-left corner of the screen. Defaults to 550.

**V\_SYNC\_RND**

:   The amount of scanlines with the vertical synchronisation pulse active. **Todo** Seems to depend on something VESA doesn't tell you. Equals 3, although two scanlines are used in legacy VGA mode 12/13.

**H\_SYNC\_PERCENT**

:   The percentage of a scanline that should have the synchronisation pulse active. Equals 8%

### = Video mode inputs

These form the request of the user/programmer.

**MARGINS\_REQUIRED**

:   The margins are used to add a visible black surrounding to the displayed picture. I assume small margins are intended to make sure the entire picture is still visible when the picture isn't perfectly centered on the screen.

:   In theory it would be possible to use margins to simulate a small screen on a larger screen, or to simulate different aspect ratios perfectly. For example, if you were setting up a 640 \* 480 video mode on a 16:10 display you could make the left and right margin 64 pixels each (with no top or bottom margins), so that it looks exactly the same as it would on a 4:3 display, rather than being stretched to fit. The opposite is also possible (e.g. displaying 16:10 video data on a 4:3 display with "letterboxing"). Unfortunately the GTF calculations don't actually support different sized left/right and top/bottom margins.

**MARGIN\_PERCENT**

:   **(Fixme: Percentage!)** Amount of margins you want to have around your screen. VESA suggests a default of 1.8 to allow for screens that do not perfectly fit the image to the center.

**INTERLACE\_REQUIRED**

:   There are two kinds of video modes, interlaced and progressive modes. Progressive modes display the full frame in one go, while interlaced modes display each other scanline in each run, taking two frames to render the complete picture. Normally, you don't want this, and several video cards don't support it, so you will normally want to supply **false** here.

**V\_LINES**

:   Vertical resolution of the display you want. For a 640x480 resolution, supply 480.

**H\_PIXELS**

:   Horizontal resolution of the display you want. For a 640x480 resolution, supply 640. Note that video cards will usually want this to be a multiple of eight because of [cell granularity](Video_Signals_And_Timing.md).

**PIXEL\_FREQ\_REQUIRED**

:   The speed of the dot clock (or pixel clock), in pixels per second. This is usually the same as the dot clock's frequency in Hz, but in some cases there's a factor two difference (2x the frequency when the clock is being doubled, half the frequency when pixels are emitted every other cycle) The dot clock is usually limited by the video card, as higher clocks are needed for higher framerates and resolutions.

**REFRESH\_RATE\_REQUIRED**

:   The amount of fields per second in Hz. This is also the number of frames per second for non-interlaced modes, or twice the number of frames per second for interlaced modes.

**H\_FREQ\_REQUIRED**

:   The desired horizontal frequency in Hz. In the most common use, you'll want this to be the maximum horizontal frequency of the monitor, to find the best refresh rate possible that doesn't violate monitor limitations.

#### Outputs

The final results of the GTF formula. These correspond to the parameters of the VGA CRTC model.

**PIXEL\_FREQ**

:   The dot clock required (check units?)

**H\_TOTAL**

:   Amount of pixels in a scanline

**LEFT\_MARGIN\_PIXELS**

:   Amount of margin at the left

**RIGHT\_MARGIN\_PIXELS**

:   Amount of margin at the right

**H\_TOTAL**

:   The duration of horizontal sync in pixels

**H\_BACK\_PORCH**

:   The amount of pixels between the horizontal sync pulse and the start of the next scanline

**H\_BACK\_PORCH**

:   The amount of pixels between the end of active display and the start of the horizontal sync pulse

**TOTAL\_V\_LINES**

:   The amount of scanlines in a frame

**TOP\_MARGIN\_LINES**

:   Amount of margin at the top.

**BOTTOM\_MARGIN\_LINES**

:   Amount of margin at the bottom

**V\_BACK\_PORCH**

:   The amount of scanlines between the Vertical Sync pulse and the start of the next field

**V\_FRONT\_PORCH**

:   The amount of scanlines between the end of the field and the start of vertical retrace

The remaining three components needed to generate a complete signal are inputs. For reference, these are: [H\_PIXELS](Video_Signals_And_Timing.md), [V\_LINES](Video_Signals_And_Timing.md) which form the resolution, and [V\_SYNC\_RND](Video_Signals_And_Timing.md), which is a constant for a given monitor.

#### Intermediates

Other results that are either byproducts, but may be useful for error and compatibility checking.

**V\_LINES\_RND**

:   Amount of active display scanlines per frame. Equals [the Y resolution](Video_Signals_And_Timing.md) unless interlaced modes are used.

**H\_PIXELS\_RND**

:   Actual horizontal resolution used. Basically contains [the X resolution](Video_Signals_And_Timing.md) rounded to the nearest allowed boundary.

**V\_FIELD\_RATE\_REQUIRED**

:   Rate of complete images being sent to the monitor per second. Unless interlaced mode is used, equals the refresh rate.

**H\_FREQ**

:   The horizontal frequency in Hz

**H\_PERIOD**

:   The time in seconds spent on a scanline

**H\_PERIOD**

:   The initial estimate of time in seconds spent on a scanline

**INTERLACE**

:   Interlaced modes are indicated by skipping half a scanline, so that the horizontal sync shifts half a period. Equals 0 or 0.5 depending on whether the interlace signal is included.

**V\_SYNC\_AND\_BACK\_PORCH**

:   The number of scanlines spent on VSync and bottom blanking

**V\_FIELD\_RATE\_ESTIMATE**

:   The initial estimate of fields per second (check unit?)

**V\_FIELD\_RATE**

:   The number of fields per second (check unit?)

**V\_FRAME\_RATE**

:   The number of frames per second (check unit?)

**TOTAL\_ACTIVE\_PIXELS**

:   The amount of horizontally visible pixels, which equals the active display plus overscan

**IDEAL\_DUTY\_CYCLE**

:   Percentage. One of the steps to compute the amount of horizontal blanking.

**IDEAL\_H\_PERIOD**

:   Optimal time to spend on a scanline. This can usually not be achieved since a scanline is a integer number of pixels.

**H\_BLANK\_PIXELS**

:   The total amount of blank pixels horizontally (including horizontal sync)

### Brendan's Sidenotes

Quoted:

I think part of the problem is that the original GTF formulas from VESA are copied from their spreadsheet, so that (for a silly example) instead of doing something like:

```
frequency = 10000000
period = 1 / frequency seconds
```

They'll do:

```
frequency_in_MHz = 10
period_in_ms = 1 / (frequency_in_MHz * 1000000) * 1000
```

And then simplify it to:

```
frequency_in_MHz = 10
period_in_ms = 1 / frequency_in_MHz / 1000
```

And then they'll remove any indication of what they've done:

```
frequency = 10
period = 1 / frequency / 1000
```

So that in the end, the formulas from VESA end up being a confusing mess where you're never too sure if there's a hidden scaling factor or not. Another simple example (that isn't made up) is "MARGINS\_PERCENT", which is a value that would range from 0 to 50 that's typically divided by 100; and isn't a value that ranges from 0 to 0.5 that doesn't need scaling.

I plan on going through the formulas again, and making sure that all variables are either in pixels, lines, seconds or hertz (with no implied/hidden milliseconds, microseconds, kilohertz, megahertz or "percent" scaling factors).

I've also noticed that some of the calculations are the same in each formula. Rather than having 3 independent/larger pieces of code, it can be split into 3 smaller pieces of code that all use the same subroutines for common things. For example, you'd be able to replace about 10 lines from each formula with "call do\_precalculations" to avoid code duplication (triplication?).

Also, I only posted "primary formulas". There's also a "secondary formula" where the results from the first set of calculations are used to find additional parameters; and there's another calculation (called the "blanking formula") for finding the values for "C\_PRIME" and "M\_PRIME" from some variables called C, M, J and K that's used for "secondary timings". I want to do the same for these formulas as I'm doing for the primary calculations. Then I need to go through all of these parameters and figure out which ones are actually useful (both for setting a video mode using VBE, and for setting a video mode in a "bare metal" video driver), and then work backwards removing redundant calculations (i.e. calculations that are only used to create information that you don't need anyway). After I've done this, I can combine it with the "common subroutines" idea, so that the entire "secondary formula" ends up being part of the "do\_postcalculations()" routine, and so that the entire blanking formula becomes part of the "do\_precalculations()" routine.

Then I want to find the valid ranges for all variables used in all calculations. This is mostly because of how I'm planning to implement it. For example, if I knew that "H\_FREQ" ranges from 50000 to 1000000 then I'd be able to use "20:12" fixed point for this variable to improve the accuracy I get from a 32-bit integer.

Finally, all of these calculations can be simplified a lot if you assume that the "default GTF values" are being used. I want to provide simplified versions of the formulas, because most of the time you can use the default GTF values and can skip a lot of work.

## See Also

### Forum

* [Getting a list of usable video modes](http://forum.osdev.org/viewtopic.php?t=19119 "topic:19119") - with emphasis on *usable*

### External Links

* <http://www.cs.unc.edu/Research/stc/FAQs/Video/GTF_V1R1.xls> is one of the GTF spreadsheets you can find on the web.
* [VGA connector](https://en.wikipedia.org/wiki/VGA_connector) on wikipedia
* [EDID](https://en.wikipedia.org/wiki/EDID) on wikipedia

Retrieved from "<https://wiki.osdev.org/index.php?title=Video_Signals_And_Timing&oldid=18071>"
