---
title: ppmtopj(1) - Linux man page
source: "https://linux.die.net/man/1/ppmtopj"
---

# ppmtopj(1) - Linux man page

## Name

ppmtopj - convert a PPM image to an HP PaintJet file

## Synopsis

**ppmtopj**

[ **-gamma** *val* ]

[ **-xpos** *val* ]

[ **-ypos** *val* ]

[ **-back** { **dark** | **lite** }]

[ **-rle** ]

[ **-center** ]

[ **-render** { **none** | **snap** | **bw** | **dither** | **diffuse** | **monodither** | **monodiffuse** | **clusterdither** | **monoclusterdither** }]

[ *ppmfile* ]

## Description

This program is part of **Netpbm** (1).

**ppmtopj** reads a PPM image as input and converts it into a format suitable to be printed by an HP PaintJet printer.

For best results, the input file should be in 8-color RGB form; i.e. it should have only the 8 binary combinations of full-on and full-off primaries. You could convert your input to this format like this:

```
pamseq 3 1 testimg.ppm >8color.pam
pnmremap -map 8color.pam testimg.pam | ppmtopj
```

Or you could use use

```
ppmdither -red 2 -green 2 -blue 2
```

## Options

**-rle**

Run length encode the image. (This can result in larger images)

**-back**

Enhance the foreground by indicating if the background is light or dark compated to the foreground.
**-render** *alg*
: Use an internal rendering algorithm (default dither).

**-gamma** *int*
: Gamma correct the image using the integer *int* as a gamma (default 0).

**-center**
: Center the image to an 8.5 by 11 page

**-xpos** *pos*
: Move by *pos* pixels in the x direction.

**-ypos** *pos*
: Move by *pos* pixels in the y direction.

## See Also

HP PaintJet XL Color Graphics Printer User's Guide, **pnmtopclxl.html** (1), **pjtoppm.html** (1), **[pamdepth](https://linux.die.net/man/1/pamdepth)** (1), **[pnmremap](https://linux.die.net/man/1/pnmremap)** (1), **[pamseq](https://linux.die.net/man/1/pamseq)** (1), **[ppmdither](https://linux.die.net/man/1/ppmdither)** (1), **pbmtolj.html** (1), **[ppmtolj](https://linux.die.net/man/1/ppmtolj)** (1), **[thinkjettopbm](https://linux.die.net/man/1/thinkjettopbm)** (1), **ppm** (1)

## Author

Copyright © 1991 by Christos Zoulas.

## Referenced By

**[pbmtolj](https://linux.die.net/man/1/pbmtolj)** (1), **[pjtoppm](https://linux.die.net/man/1/pjtoppm)** (1), **[pnmtopclxl](https://linux.die.net/man/1/pnmtopclxl)** (1)