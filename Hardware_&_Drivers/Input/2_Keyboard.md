---
title: "Talk:PS/2 Keyboard"
date: "2 February 2015, at 22:00."
---

## Todo

Would benefit from code to initialize the keyboard [Makerimages](https://wiki.osdev.org/User:Makerimages "User:Makerimages")

Add info on: scan codes, changing led lights, handle shift/caps etc, etc... - [Jhawthorn](https://wiki.osdev.org/User:Jhawthorn "User:Jhawthorn")
Maybe change name to "Keyboard programming" or similar, since it's not only about getting a key.

:   How about changing the name to just 'Keyboards'? I've noticed that this is the only page on the wiki dealing with just keyboards, so it would make some sense. --Alboin

    :   Would this be okay? --Alboin

        :   I'd call it [PS2 Keyboard](PS2_Keyboard.md "PS2 Keyboard") - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 08:15, 14 July 2007 (CDT)

            :   Moved and done. --Alboin

                :   Heh - I broke stuff! This should be a (platform neutral) "PS/2 Keyboards" page, and shouldn't have any information about "PS/2 Controller" or other types of keyboard (e.g. we should have a "USB Keyboard" or "USB HID" page). We probably also need a generic "User Input" page too. --[Brendan](https://wiki.osdev.org/index.php?title=User:Brendan&action=edit&redlink=1 "User:Brendan (page does not exist)") 23:05, 24 March 2012 (CDT)

## Broken forum link

The link to the thread about "loading Arabic fonts" takes me to a thread titled "what is sequence to be followed for developing ones own OS?" instead. --[Messiahandrw](https://wiki.osdev.org/User:Messiahandrw "User:Messiahandrw") 15:02, 15 August 2009 (UTC)

:   Looks like a MT post number. I'd have to find the conversion table again to find the new number - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 10:02, 19 August 2009 (UTC)

    :   PS. the file has gone amiss. It will be september when I get back to the machine where there should be a copy... <http://forum.osdev.org/viewtopic.php?p=83433#p83433>

## Escaped Scancodes

In the example, shouldn't:

```cpp
if (escaped) new_scan_code += 256;
```asm
be more something like this ?

```cpp
if (escaped)
{
 new_scan_code += 256;
 escaped = 0;
}
```

- [Hitchhikr](https://wiki.osdev.org/index.php?title=User:Hitchhikr&action=edit&redlink=1 "User:Hitchhikr (page does not exist)") 04:01, 12 October 2010 (UTC)

:   It is indeed better, fixed - [Combuster](https://wiki.osdev.org/User:Combuster "User:Combuster") 09:20, 15 October 2010 (UTC)

Retrieved from "<https://wiki.osdev.org/index.php?title=Talk:PS/2_Keyboard&oldid=17517>"
