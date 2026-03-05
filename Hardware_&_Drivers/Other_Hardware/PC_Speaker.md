---
title: "PC Speaker"
date: "21 December 2023, at 11:08."
---

The PC Speaker is the most primitive sound device available on PC compatible systems. It is characterized by the distinctive "beeps" and "squeaks" that it can be made to produce, and is therefore sometimes referred to as the "PC Beeper" or the "PC Squeaker".

## Contents

* [1 The Raw Hardware](#the-raw-hardware)
* [2 Modes of Operation](#modes-of-operation)
  + [2.1 Through the Programmable Interval Timer (PIT)](#through-the-programmable-interval-timer-pit)
  + [2.2 Pulse Width Modulation](#pulse-width-modulation)
    - [2.2.1 How It Works](#how-it-works)
    - [2.2.2 Setting It Up](#setting-it-up)
    - [2.2.3 Playing the Audio](#playing-the-audio)
* [3 Sample Code](#sample-code)
* [4 See Also](#see-also)
  + [4.1 External links](#external-links)
  + [4.2 Forum Threads](#forum-threads)

## The Raw Hardware

The speaker itself has two possible positions, "in" and "out". This position can be set through bit 1 of port 0x61 on the [Keyboard Controller](../Input/Keyboard_Controller.md "Keyboard Controller"). If this bit is set (=1), the speaker will move to the "out" position, if it is cleared (=0) then the speaker will move to the "in" position. Moving in and out repeatedly produces audible tones if the speed of repetition (the frequency) is within the range the speaker can reproduce and the human ear can hear. Also, a single movement in or out makes a click sound because it's so fast. Thus, a frequency which is too low to be heard as a tone may be heard as a rattle or buzz. (In fact, any frequency produced by this system also produces higher frequencies; look up "square wave harmonics" if you're interested.)

## Modes of Operation

### Through the Programmable Interval Timer (PIT)

The PC Speaker can be connected directly to the output of timer number 2 on the [Programmable Interval Timer](../Timers/Programmable_Interval_Timer.md "Programmable Interval Timer") by setting bit 0 of port 0x61 (=1). In this mode, when the timer goes "high" (=1) the speaker will move to the "out" position. Likewise, when the timer goes "low" (=0) the speaker will move to the "in" position. By changing the frequency at which timer 2 "ticks", the PC Speaker can be made to output sound of the same frequency.
This mode is very popular because it is easy to program and because it is asynchronous from the rest of the computer's operation, meaning that it takes very little CPU time.
It should also be noted that this is the "official" way to program the PC Speaker and, if a sound card is present, should be the only way that the PC Speaker is programmed.

### Pulse Width Modulation

In the absence of a real sound card, the PC Speaker can be used to output low quality digital sound. As stated earlier, the speaker itself has only two possible positions, "in" and "out". More positions are needed though in order to play digital sound. Typically, 256 positions (8 bits) are considered adequate to play comprehensible audio. One popular method used by many early PC games to overcome this limitation is called pulse-width modulation. This technique uses the physical properties of the speaker to allow it to output the (relatively) complex sounds that exist in 8-bit audio.

#### How It Works

The PC Speaker takes approximately 60 millionths of a second to change positions. This means that if the position of the speaker is changed from "in" to "out" and then changed back in less than 60 microseconds, the speaker did not have enough time to fully reach the "out" position. By precisely adjusting the amount of time that the speaker is left "out", the speaker's position can be set to anywhere between "in" and "out", allowing the speaker to form more complex sounds.

#### Setting It Up

You should first have the PIT interrupt you each time the speaker's position needs to be changed. To play standard audio, the CPU needs to be interrupted 44100 times every second. The easiest way to do this is to (re)program timer zero (0) to interrupt you at 44100Hz.

You also need a way to actually change the speaker's position. This could be done simply through bit 1 of port 0x61, but this option is too slow to be practical. Instead, it is best to (re)program timer 2 to properly set the position of the speaker for you while you wait for the next interrupt (or do other, more useful things with any spare CPU time).

#### Playing the Audio

When the PIT interrupts you, you need to program PIT timer 2 so that it puts the PC Speaker in the "out" position for a fraction of 60 microseconds. For 8-bit audio, the number of microseconds can be calculated like this:

```
 microseconds = (sample * 60) / 255;
```

## Sample Code

This will work on real hardware and in QEMU if it started with `-audiodev pa,id=speaker -machine pcspk-audiodev=speaker`. The code also changes the PIT timer 2 frequency, so you will have to reset that when you're done "beep"ing :)

```cpp
 //Play sound using built-in speaker
 static void play_sound(uint32_t nFrequence) {
 	uint32_t Div;
 	uint8_t tmp;
 
        //Set the PIT to the desired frequency
 	Div = 1193180 / nFrequence;
 	outb(0x43, 0xb6);
 	outb(0x42, (uint8_t) (Div) );
 	outb(0x42, (uint8_t) (Div >> 8));
 
        //And play the sound using the PC speaker
 	tmp = inb(0x61);
  	if (tmp != (tmp | 3)) {
 		outb(0x61, tmp | 3);
 	}
 }
 
 //make it shut up
 static void nosound() {
 	uint8_t tmp = inb(0x61) & 0xFC;
     
 	outb(0x61, tmp);
 }
 
 //Make a beep
 void beep() {
 	 play_sound(1000);
 	 timer_wait(10);
 	 nosound();
          //set_PIT_2(old_frequency);
 }
```

## See Also

### External links

* [Wikipedia on pulse-width modulation](https://en.wikipedia.org/wiki/Pulse-width_modulation)

### Forum Threads

* [Sample PC speaker code](http://forum.osdev.org/viewtopic.php?f=13&t=17293)

Retrieved from "<https://wiki.osdev.org/index.php?title=PC_Speaker&oldid=28528>"
