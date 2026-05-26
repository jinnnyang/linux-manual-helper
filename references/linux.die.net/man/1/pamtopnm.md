---
title: pamtopnm(1) - Linux man page
source: "https://linux.die.net/man/1/pamtopnm"
---

# pamtopnm(1) - Linux man page

## Name

pamtopnm - convert PAM image to PBM, PGM, or PPM

## Synopsis

**pamtopnm**

[ **-assume** ]

[ *pnmfile* ]

Minimum unique abbreviation of option is acceptable. You may use double hyphens instead of single hyphen to denote options. You may use white space in place of the equals sign to separate an option name from its value.

## Description

This program is part of **Netpbm** (1).

**pamtopnm** reads a PAM image as input and produces an equivalent PBM, PGM, or PPM (i.e. PNM) image, whichever is most appropriate, as output.

**pamtopnm** assumes the PAM image represents the information required for a PBM, PGM, or PPM image if its tuple type is 'BLACKANDWHITE', 'GRAYSCALE', or 'RGB' and its depth and maxval are appropriate. If this is not the case, **pamtopnm** fails.

However, you can override the tuple type requirement with the **-assume** option.

As with any Netpbm program that reads PAM images, **pamtopnm** also reads PNM images as if they were PAM. In that case, **pamtopnm** 's functions reduces to simply copying the input to the output. But this can be useful in a program that doesn't know whether its input is PAM or PNM but needs to feed it to a program that only recognizes PNM.

## Options

**-assume**

: When you specify **-assume** , you tell **pamtopnm** that you personally vouch for the fact that the tuples contain the same data as belongs in the channels of a PBM, PGM, or PPM file. The depth must still conform, though, so to truly force a conversion, you may have to run the input through **pamchannel** first. But be careful with **-assume** . When you -assume, you make an -ass of u and me.

## See Also

**[pbmtopgm](https://linux.die.net/man/1/pbmtopgm)** (1), **[pamditherbw](https://linux.die.net/man/1/pamditherbw)** (1), **[pgmtoppm](https://linux.die.net/man/1/pgmtoppm)** (1), **[ppmtopgm](https://linux.die.net/man/1/ppmtopgm)** (1), **pam** (1), **pnm** (1), **pbm** (1), **pgm** (1), **ppm** (1)

## History

**pamtopnm** was new, along with the PAM format, in Netpbm 9.7 (August 2000).

## Referenced By

**[infotopam](https://linux.die.net/man/1/infotopam)** (1), **[pambackground](https://linux.die.net/man/1/pambackground)** (1), **[pambayer](https://linux.die.net/man/1/pambayer)** (1), **[pamgauss](https://linux.die.net/man/1/pamgauss)** (1), **[pamseq](https://linux.die.net/man/1/pamseq)** (1), **[pamstack](https://linux.die.net/man/1/pamstack)** (1), **[pamthreshold](https://linux.die.net/man/1/pamthreshold)** (1), **[pamtopam](https://linux.die.net/man/1/pamtopam)** (1), **[pamtotiff](https://linux.die.net/man/1/pamtotiff)** (1), **[pgmtopgm](https://linux.die.net/man/1/pgmtopgm)** (1), **[pnmtopnm](https://linux.die.net/man/1/pnmtopnm)** (1), **[ppmtoppm](https://linux.die.net/man/1/ppmtoppm)** (1)