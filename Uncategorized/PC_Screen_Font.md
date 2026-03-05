---
title: "PC Screen Font"
date: "11 January 2026, at 19:04."
---

On every Linux distribution, console fonts can be found with the extension `.psf` or `.psfu`. These can be located by entering `whereis consolefonts` on a terminal. This article describes how to display those fonts on graphical screen, with the advantage of not having to modify the fonts, instead directly using the ones shipped by the Linux distributions. The other advantage is that
PSF fonts can store the whole Unicode character set, although consolefonts have maximum 512 glyphs.

There are two versions of PSF, PSF 1 and PSF 2. Each of these versions can be detected using their magic number.
This page assumes a PSF 2 font is being used.

## Contents

* [1 Structure of file](#structure-of-file)
  + [1.1 File Header](#file-header)
  + [1.2 Glyphs](#glyphs)
  + [1.3 Unicode Table](#unicode-table)
* [2 Dealing with PSF](#dealing-with-psf)
* [3 Loading the font](#loading-the-font)
* [4 Displaying a character](#displaying-a-character)
* [5 See Also](#see-also)
* [6 External Links](#external-links)

## Structure of file

A PSF file consists of a header, bitmaps for the glyphs and optionally a Unicode character translation table.

### File Header

It's a fixed chunk at the beginning of the file. The version must be detected before proceeding into parsing the font file.

```cpp
#define PSF1_FONT_MAGIC 0x0436

/*
    For PSF1 glyph width is always = 8 bits
    and glyph height = characterSize
*/
typedef struct {
    uint16_t magic; // Magic bytes for identification.
    uint8_t fontMode; // PSF font mode.
    uint8_t characterSize; // PSF character size.
} PSF1_Header;

#define PSF_FONT_MAGIC 0x864ab572

/*
    PSF2
*/
typedef struct {
    uint32_t magic;         /* magic bytes to identify PSF */
    uint32_t version;       /* zero */
    uint32_t headersize;    /* offset of bitmaps in file, 32 */
    uint32_t flags;         /* 0 if there's no unicode table */
    uint32_t numglyph;      /* number of glyphs */
    uint32_t bytesperglyph; /* size of each glyph */
    uint32_t height;        /* height in pixels */
    uint32_t width;         /* width in pixels */
} PSF_font;
```markdown
### Glyphs

Each glyph is a bitmap, encoded the same way as [VGA Fonts](../Hardware_&_Drivers/Video/VGA_Fonts.md "VGA Fonts"). For a 8x16 font, each glyph is 16 bytes long, and every byte encodes exactly one row of the glyph.

```
00000000b  byte  0
00000000b  byte  1
00000000b  byte  2
00010000b  byte  3
00111000b  byte  4
01101100b  byte  5
11000110b  byte  6
11000110b  byte  7
11111110b  byte  8
11000110b  byte  9
11000110b  byte 10
11000110b  byte 11
11000110b  byte 12
00000000b  byte 13
00000000b  byte 14
00000000b  byte 15
```cpp
For glyphs where the width isn't divisible by 8, there will be padding bits added to make the line divisible on a byte boundary. ￼ As an example inspired from [PC Screen Font - Wikipedia](https://wiki.osdev.org/index.php?title=/en.wikipedia.org/wiki/PC_Screen_Font&action=edit&redlink=1 "/en.wikipedia.org/wiki/PC Screen Font (page does not exist)"), the below psf glyph for O is 12x12. Since 12 isn't divisible by 8, 4 padding bits are added to make each line divisible by a byte.

```
 Glyph Data  padding   
|-----------|----|
111111111111 0000
111111111111 0000
110000000011 0000
110000000011 0000
110000000011 0000
110000000011 0000
110000000011 0000
110000000011 0000
110000000011 0000
110000000011 0000
111111111111 0000
111111111111 0000
```markdown
### Unicode Table

If the flags in the PSF header is 1, it indicates that the font has a Unicode table for glyph mapping. Without such a table, Unicode characters and glyphs are mapped identically, so first glyph is for Unicode character 0, second glyph for Unicode character 1 and so forth.

The table is as follows: each glyph has a variable length record. Those are very similar to lines in a text file, only here lines are ended in 0xFF character not '\n' (0x0A). The nth line describes the nth glyph's mappings. Every line contains at least one, but possibly more UTF-8 character sequences.

## Dealing with PSF

Although there are lot of PSF editors out there, most of them are broken or hard to use. So it is recommended to use two Perl scripts instead: [readpsf, writepsf](https://github.com/talamus/solarize-12x29-psf/). These scripts can convert PSF into easily editable ASCII text file or a bitmap image that can be opened with any image editing program.

## Loading the font

As described in [VGA Fonts](../Hardware_&_Drivers/Video/VGA_Fonts.md "VGA Fonts"), there are several options. For simplicity, in this example the font will be embedded into the kernel executable. Here's how to convert PSF into an [ELF](../Development_Tools_&_Languages/Formats/ELF.md "ELF") that can be linked with a kernel executable:

```yaml
objcopy -O elf64-x86-64 -B i386 -I binary font.psf font.o
readelf -s font.o

Symbol table '.symtab' contains 5 entries:
   Num:    Value          Size Type    Bind   Vis      Ndx Name
     0: 0000000000000000     0 NOTYPE  LOCAL  DEFAULT  UND 
     1: 0000000000000000     0 SECTION LOCAL  DEFAULT    1 
     2: 0000000000000000     0 NOTYPE  GLOBAL DEFAULT    1 _binary_font_psf_start
     3: 0000000000008020     0 NOTYPE  GLOBAL DEFAULT    1 _binary_font_psf_end
     4: 0000000000008020     0 NOTYPE  GLOBAL DEFAULT  ABS _binary_font_psf_size
```

The resulting object exports three symbols that can be referenced as any other variables (using `extern` in C for example).

Before the font can be used, first the Unicode table has to be decoded. This is tricky and dynamic memory allocation is required (`calloc()` here), but the good news it is optional if the "first glyph for character 0, second glyph for character 1, etc." scheme is fine.

```cpp
/* import the font contained in the object file created above */
extern char _binary_font_psf_start;
extern char _binary_font_psf_end;

uint16_t *unicode;

void psf_init()
{
    uint16_t glyph = 0;
    /* cast the address to PSF header struct */
    PSF_font *font = (PSF_font*)&_binary_font_psf_start;
    /* is there a unicode table? */
    if (font->flags == 0) {
        unicode = NULL;
        return; 
    }

    /* get the offset of the table */
    char *s = (char *)(
    (unsigned char*)&_binary_font_psf_start +
      font->headersize +
      font->numglyph * font->bytesperglyph
    );
    /* allocate memory for translation table */
    unicode = calloc(USHRT_MAX, 2);
    while(s < (unsigned char*)&_binary_font_psf_end) {
        uint16_t uc = (uint16_t)((unsigned char *)s[0]);
        if(uc == 0xFF) {
            glyph++;
            s++;
            continue;
        } else if(uc & 128) {
            /* UTF-8 to unicode */
            if((uc & 32) == 0 ) {
                uc = ((s[0] & 0x1F)<<6)+(s[1] & 0x3F);
                s++;
            } else
            if((uc & 16) == 0 ) {
                uc = ((((s[0] & 0xF)<<6)+(s[1] & 0x3F))<<6)+(s[2] & 0x3F);
                s+=2;
            } else
            if((uc & 8) == 0 ) {
                uc = ((((((s[0] & 0x7)<<6)+(s[1] & 0x3F))<<6)+(s[2] & 0x3F))<<6)+(s[3] & 0x3F);
                s+=3;
            } else
                uc = 0;
        }
        /* save translation */
        unicode[uc] = glyph;
        s++;
    }
}
```markdown
## Displaying a character

It is assumed that a linear frame buffer has been set up properly and plotting pixels is possible. This example uses 32 bit RGBA format, but can be adapted to other formats easily.

```cpp
/* the linear framebuffer */
extern char *fb;
/* number of bytes in each line, it's possible it's not screen width * bytesperpixel! */
extern int scanline;
/* import the font contained in the object file created above */
extern char _binary_font_start[];

#define PIXEL uint32_t   /* pixel pointer */
 
void putchar(
    /* note that this is int, not char as it's a unicode character */
    unsigned short int c,
    /* cursor position on screen, in characters not in pixels */
    int cx, int cy,
    /* foreground and background colors, say 0xFFFFFF and 0x000000 */
    uint32_t fg, uint32_t bg)
{
    /* cast the address to PSF header struct */
    PSF_font *font = (PSF_font*)&_binary_font_psf_start;
    /* unicode translation */
    if(unicode != NULL) {
        c = unicode[c];
    }
    /* get the glyph for the character. If there's no
       glyph for a given character, we'll display the first glyph. */
    unsigned char *glyph =
     (unsigned char*)&_binary_font_psf_start +
     font->headersize +
     (c>0&&c<font->numglyph?c:0)*font->bytesperglyph;
    /* calculate the upper left corner on screen where we want to display.
       we only do this once, and adjust the offset later. This is faster. */
    int offs =
        (cy * font->height * scanline) +
        (cx * (font->width + 1) * sizeof(PIXEL));
    
    /* Calculate the number of bytes for a line in a glyph. If the
    glyph width isn't byte aligned, then it is rounded up to be byte aligned. */    
    uint32_t bytesPerGlyphLine = (width + 7) / 8;
    /* finally display pixels according to the bitmap */
    int x, y, line
    for(y = 0; y < font->height; y++){
        /* save the starting position of the line */
        line = offs;
        /* Calulate where the first byte for this line of the glyph is. */
        unsigned char* currentByte = glyph + (bytesPerGlyphLine * y);
        /* Start with a mask at this byte's MSB */
        uint8_t mask = 1<< 7;
        /* display a row */
        for(x = 0; x <font->width; x++){
            *((PIXEL*)(fb + line)) = (*currentByte & mask) ? fg : bg;
            mask >>= 1;
            if (mask == 0){
                /* We have read this byte of the glyph.
                Reset mask and move to next byte */
                mask = 1<<7;
                currentByte += 1;
            }
            /* adjust to the next pixel in framebuffer */
            line += sizeof(PIXEL);
        }
        /* adjust to the next line in framebuffer */
        offs  += scanline;
    }
}
```

With this code, strings can be displayed on a linear frame buffer. Please note that this code is not optimal, it's for demonstration purposes, but it's a good start.

Calculating the offsets with width + 1 is necessary to keep one pixel distance between glyphs on screen. Without some fonts became unreadable. This is also what the original [VGA hardware](../Hardware_&_Drivers/Other_Hardware/VGA_Hardware.md "VGA Hardware") did, it used 8x16 fonts, but actually displayed them as 9x16. Casting the glyph before doing `AND` with the mask is necessary to support font widths up to 32 pixels.

Using 8 pixel width would require an unsigned char, but 9 pixels an unsigned short. This way the same code can be used even if the required size is unknown at compilation time (as it depends on the font loaded).

It may be tempting to replace `PIXEL` and line with an array, but that won't work on all hardware, as `scanline` is given in bytes, and nobody actually said that it must be a multiple of `PIXEL` (very unlikely, but possible).

## See Also

* [VGA Fonts](../Hardware_&_Drivers/Video/VGA_Fonts.md "VGA Fonts")
* [Scalable Screen Font](Scalable_Screen_Font.md "Scalable Screen Font") - comes with a small, free ANSI C rendering library
* [Loading Icons](Loading_Icons.md "Loading Icons")

## External Links

* <http://www.win.tue.nl/~aeb/linux/kbd/font-formats-1.html> PC Screen Font format description
* <https://en.wikipedia.org/wiki/PC_Screen_Font> Wikipedia on PC Screen Font
* <https://github.com/talamus/solarize-12x29-psf/blob/master/readpsf> Perl script to convert PSF into txt or bmp.
* <https://github.com/talamus/solarize-12x29-psf/blob/master/writepsf> Perl script to convert txt or bmp into PSF.

Retrieved from "<https://wiki.osdev.org/index.php?title=PC_Screen_Font&oldid=29858>"
