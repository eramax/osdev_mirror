---
title: "TKisem"
date: "3 November 2011, at 09:43."
---

Tkisem is "an instructional emulator for version 8 of the SPARC instruction set with a GUI based on Tcl/Tk." It seems to be mostly complete, but not quite as robust as QEMU. However, it may be a better starting point for learning Sparc Assembly language. It does have a non-standard MMU implementation.

## Contents

* [1 Running Tkisem](#running-tkisem)
* [2 Installation](#installation)
* [3 Tips](#tips)
* [4 Web Links](#web-links)

## Running Tkisem

To run the simulator, you need to have TCL 8.0 and TK installed. If you see missing library problems on Linux, just create a symlink from the the current version to the version Tkisem is looking for.

Windows and Linux both support **tkisem**; Linux additionally provides **gxisem**, which has a X11 interface.

## Installation

There are installation instructions and lab manuals along with binaries in the distribution.

## Tips

If you install TKisem on Windows, you may have trouble running **as** and **ld**. If you get a stack fault, try running the commands **as-isem** and **ld-isem** instead of **isem-as** and **isem-ld**. Also don't forget to add the programs to your PATH.

## Web Links

* [Project homepage](http://www.cs.unm.edu/~maccabe/OLD/tkisem/begin.html)
* [Windows Binaries and lab manuals](http://www.comp.mq.edu.au/units/comp226/resources/tkisem.html)
* [Slackware Linux Binaries](http://slackware.cs.utah.edu/pub/linuxpackages/Slackware-9.1/X11/tkisem)
* [Archived Debian sources](http://archive.debian.net/woody/tkisem)
* [Archived Ubuntu sources](http://old-releases.ubuntu.com/ubuntu/pool/universe/t/tkisem/)

Retrieved from "<https://wiki.osdev.org/index.php?title=TKisem&oldid=12152>"
