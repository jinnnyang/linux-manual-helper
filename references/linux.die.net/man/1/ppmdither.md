---
title: "ppmdither(1): ordered dither for color images - Linux man page"
source: "https://linux.die.net/man/1/ppmdither"
---

# ppmdither(1) - Linux man page

## Name

ppmdither - ordered dither for color images

## Synopsis

**ppmdither**

[ **-dim** *power* ]

[ **-red** *shades* ]

[ **-green** *shades* ]

[ **-blue** *shades* ]

[ *ppmfile* ]

## Description

This program is part of **Netpbm** (1).

**ppmdither** reads a PPM image as input, and applies dithering to it to reduce the number of colors used down to the specified number of shades for each primary. The default number of shades is red=5, green=9, blue=5, for a total of 225 colors. To convert the image to a binary rgb format suitable for color printers, use -red 2 -green 2 -blue 2.

You can do another kind of dither -- Floyd-Steinberg -- with **pnmquant** or **pnmremap** .

## Options

**-dim** *power*

: The size of the dithering matrix. The dithering matrix is a square whose dimension is a power of 2. *power* is that power of 2. The default is 4, for a 16 by 16 matrix.

**-red** *shades*
: The number of red shades to be used, including black; minimum of 2.

**-green** *shades*
: The number of green shades to be used, including black; minimum of 2.

**-blue** *shades*
: The number of blue shades to be used, including black; minimum of 2.

## See Also

**[pamdepth](https://linux.die.net/man/1/pamdepth)** (1), **[pnmquant](https://linux.die.net/man/1/pnmquant)** (1), **[pnmremap](https://linux.die.net/man/1/pnmremap)** (1), **ppm** (1)

## Author

Copyright © 1991 by Christos Zoulas.

## Referenced By

**[jpegtopnm](https://linux.die.net/man/1/jpegtopnm)** (1), **[pnmcolormap](https://linux.die.net/man/1/pnmcolormap)** (1), **[ppmcie](https://linux.die.net/man/1/ppmcie)** (1), **[ppmforge](https://linux.die.net/man/1/ppmforge)** (1), **[ppmtobmp](https://linux.die.net/man/1/ppmtobmp)** (1), **[ppmtopj](https://linux.die.net/man/1/ppmtopj)** (1)