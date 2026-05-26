---
title: "gl_setwritemode(3): set font writemode flags - Linux man page"
source: "https://linux.die.net/man/3/gl_setwritemode"
---

# gl_setwritemode(3) - Linux man page

## Name

gl_setwritemode - set the font writemode flags

## Synopsis

**#include <vgagl.h>**

**void gl_setwritemode(int** *m* **);**

## Description

Sets the writemode flags for the font routines. It must be the sum of exactly one choice out of the following two groups:

**WRITEMODE_MASKED**
**WRITEMODE_OVERWRITE** (default)
: If **WRITEMODE_MASKED** is set, only foreground pixels of the font are used for write operations; the screen background is not erased.

**FONT_COMPRESSED**
**FONT_EXPANDED** (default)
: If **FONT_COMPRESSED** is set, text writes will use the compressed bit-per-pixel font rather than the expanded font (which would be slightly faster).

## See Also

**[svgalib](https://linux.die.net/man/7/svgalib)** (7), **[vgagl](https://linux.die.net/man/7/vgagl)** (7), **svgalib.conf** (5), **[threedkit](https://linux.die.net/man/7/threedkit)** (7), **testgl** (1), **[gl_colorfont](https://linux.die.net/man/3/gl_colorfont)** (3), **[gl_expandfont](https://linux.die.net/man/3/gl_expandfont)** (3), **[gl_font8x8](https://linux.die.net/man/3/gl_font8x8)** (3), **[gl_hline](https://linux.die.net/man/3/gl_hline)** (3), **[gl_line](https://linux.die.net/man/3/gl_line)** (3), **[gl_setfont](https://linux.die.net/man/3/gl_setfont)** (3), **[gl_setfontcolors](https://linux.die.net/man/3/gl_setfontcolors)** (3), **[gl_write](https://linux.die.net/man/3/gl_write)** (3), **[gl_writen](https://linux.die.net/man/3/gl_writen)** (3).

## Author

This manual page was edited by Michael Weller <[eowmob@exp-math.uni-essen.de](mailto:eowmob@exp-math.uni-essen.de)>. The exact source of the referenced demo as well as of the original documentation is unknown.

It is very likely that both are at least to some extent are due to Harm Hanemaayer <[H.Hanemaayer@inter.nl.net](mailto:H.Hanemaayer@inter.nl.net)>.

Occasionally this might be wrong. I hereby asked to be excused by the original author and will happily accept any additions or corrections to this first version of the svgalib manual.

## Referenced By

**[gl_bcircle](https://linux.die.net/man/3/gl_bcircle)** (3), **[gl_circle](https://linux.die.net/man/3/gl_circle)** (3), **[gl_fillcircle](https://linux.die.net/man/3/gl_fillcircle)** (3), **[gl_printf](https://linux.die.net/man/3/gl_printf)** (3)