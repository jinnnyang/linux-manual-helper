---
title: pnmquant(1) - Linux man page
source: "https://linux.die.net/man/1/pnmquant"
---

# pnmquant(1) - Linux man page

## Name

pnmquant - quantize the colors in a Netpbm image to a smaller set

## Synopsis

**pnmquant** [ **-center** | **-meancolor** | **-meanpixel** ] [ **-floyd** | **-fs** ] [ **-nofloyd** | **-nofs** ] [ **-spreadbrightness** | **-spreadluminosity** ] *ncolors* [ *pnmfile* ]

## Description

This program is part of **Netpbm** (1).

**pnmquant** reads a PNM image as input. It chooses *ncolors* colors to best represent the image, maps the existing colors to the new ones, and writes a PNM image as output.

All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one to designate an option. You may use either white space or equals signs between an option name and its value.

This program is simply a combination of **pnmcolormap** and **pnmremap** , where the colors of the input are remapped using a color map which is generated from the colors in that same input. The options have the same meaning as in those programs. See their documentation to understand **pnmquant** .

It is much faster to call **pnmcolormap** and **pnmremap** directly than to run **pnmquant** . You save the overhead of the Perl interpreter and creating two extra processes. **pnmquant** is just a convenience.

**pnmquant** did not exist before Netpbm 9.21 (January 2001). Before that, **ppmquant** did the same thing, but only on PPM images. **ppmquant** continues to exist, but is only a front end (for name compatibility) to **pnmquant** .

## See Also

**[pnmcolormap](https://linux.die.net/man/1/pnmcolormap)** (1), **[pnmremap](https://linux.die.net/man/1/pnmremap)** (1), **[ppmquantall](https://linux.die.net/man/1/ppmquantall)** (1), **[pamdepth](https://linux.die.net/man/1/pamdepth)** (1), **[ppmdither](https://linux.die.net/man/1/ppmdither)** (1), **[ppmquant](https://linux.die.net/man/1/ppmquant)** (1), **pnm** (1)

## Referenced By

**[jpegtopnm](https://linux.die.net/man/1/jpegtopnm)** (1), **[pamtosvg](https://linux.die.net/man/1/pamtosvg)** (1), **[pamtotga](https://linux.die.net/man/1/pamtotga)** (1), **[pnmindex](https://linux.die.net/man/1/pnmindex)** (1), **[pnmrotate](https://linux.die.net/man/1/pnmrotate)** (1), **[pnmshear](https://linux.die.net/man/1/pnmshear)** (1), **[pnmtopalm](https://linux.die.net/man/1/pnmtopalm)** (1), **[ppmcie](https://linux.die.net/man/1/ppmcie)** (1), **[ppmforge](https://linux.die.net/man/1/ppmforge)** (1), **[ppmpat](https://linux.die.net/man/1/ppmpat)** (1), **[ppmtobmp](https://linux.die.net/man/1/ppmtobmp)** (1), **[ppmtoleaf](https://linux.die.net/man/1/ppmtoleaf)** (1), **[ppmtomitsu](https://linux.die.net/man/1/ppmtomitsu)** (1)