---
title: "im_text(3): render utf-8 text string into image - Linux man page"
source: "https://linux.die.net/man/3/im_text"
---

# im_text(3) - Linux man page

## Name

im_text - render a utf-8 text string into an image

## Synopsis

**#include <vips/vips.h>**

**int im_text( out, text, font, width, alignment, dpi )**  
**IMAGE *out;**  
**const char *text;**  
**const char *font;**  
**int width;**  
**int alignment;**  
**int dpi;**

## Description

*****im_text** (3)*** makes an image containing the text string rendered as a bitmap with Pango. The result is a one band 8 bit image with 0 - 255 as black to white. The string may contain Pango markup, for example "<i>The</i>Guardian".

Fonts are specified pango-style as "family style size", for example "sans 12" or "times italic 14".

The **width** parameter, if greater than zero, gives the line width to wrap at.

**alignment** can be 0, 1 or 2 for right, centre and left alignment.

**dpi** is the resolution to render the text at. 300 is good for print, 100 for displays.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_plotmask](https://linux.die.net/man/3/im_plotmask)** (3)* , ***[im_insertplace](https://linux.die.net/man/3/im_insertplace)** (3)*

## Copyright

National Gallery 2004