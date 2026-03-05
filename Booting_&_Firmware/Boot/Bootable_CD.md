---
title: "Bootable CD"
date: "9 July 2023, at 18:54."
---

This brief tutorial is about how to create your own bootable CD. For information about bootable CDs see [El-Torito](../Bootloaders/El-Torito.md "El-Torito") and [ISO 9660](../../OS_Development_&_Theory/Filesystems/ISO_9660.md "ISO 9660")

| Difficulty level |
| --- |
| [Difficulty 1.png](../../Uncategorized/Difficulty_1.png.md) Beginner |

## Requirements

you'll need the following:

* [mkisofs](../../Uncategorized/Mkisofs.md "Mkisofs")
* your favourite cd burning program
* a 1.44M floppy image, 1474560 bytes to be exact. See [Disk Images](../../Uncategorized/Disk_Images.md "Disk Images") for a list of programs that can help you.

## How it works

First, lets go to the directory where your floppy image (floppy.img) is located:

```tcl
cd ~/myosname
```

First we create an directory to store the contents of the CD:

```
mkdir cdcontents
```

Next we copy everything we want on the cd into here

```cpp
cp files/* cdcontents
```

You can create extra subdirectories if necessary. After that, we need to copy our floppy image in there as well

```
cp floppy.img cdcontents
```

Now our directory stores all we need. We can continue creating the CD image:

```
mkisofs -o mybootcd.iso -V MyOSName -b floppy.img cdcontents
```

This will create the cd image:

|  |  |
| --- | --- |
| -o mybootcd.iso | send output to mybootcd.iso |
| -V MyOSName | the CD's volume label is MyOSName |
| -b floppy.img | this is the boot image. Note that its both located in the current directory and in the cd's directory |
| cdcontents | this is the directory where all the files are to be taken from |

If you have done everything correct, a cd image is created in the current directory. You can burn this image to CD with your favorite cd burner application.

## See Also

* [Bootable El-Torito CD with GRUB Legacy](../Bootloaders/Bootable_El-Torito_CD_with_GRUB_Legacy.md "Bootable El-Torito CD with GRUB Legacy") - how to create a "no emulation" bootable CD

Retrieved from "<https://wiki.osdev.org/index.php?title=Bootable_CD&oldid=28038>"
