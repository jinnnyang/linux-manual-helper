---
title: "gl_setfont(3): set text font to be used - Linux man page"
source: "https://linux.die.net/man/3/gl_setfont"
---

# gl_setfont(3) - Linux man page

## Name

gl_setfont - set the text font to be used

## Synopsis

**#include <vgagl.h>**

**void gl_setfont(int** *fw* **, int** *fh* **, void *** *fp* **);**

## Description

Use the font stored as character bitmaps at *fp* , with characters of size ( *fw* , *fh* ), as the basic font for write operations. Note that the font included in the library must be expanded first, because it is stored bit-per-pixel; this is not required if the **FONT_COMPRESSED** ***[gl_setwritemode](https://linux.die.net/man/3/gl_setwritemode)** (3)* flag is set.

## See Also

***[svgalib](https://linux.die.net/man/7/svgalib)** (7)* , ***[vgagl](https://linux.die.net/man/7/vgagl)** (7)* , ***svgalib.conf** (5)* , ***[threedkit](https://linux.die.net/man/7/threedkit)** (7)* , ***testgl** (1)* , ***[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3)* , ***[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3)* , ***[gl_font8x8](https://linux.die.net/man/3/gl_font8x8)** (3)* , ***[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3)* , ***[gl_write](https://linux.die.net/man/3/gl_write)** (3)* , ***[gl_writen](https://linux.die.net/man/3/gl_writen)** (3)* .

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_printf](https://linux.die.net/man/3/gl_printf)** (3)