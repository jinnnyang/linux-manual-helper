---
title: "pamdepth(1): change maxval in Netpbm image - Linux man page"
source: "https://linux.die.net/man/1/pamdepth"
---

# pamdepth(1) - Linux man page

## Name

pamdepth - change the maxval in a Netpbm image

## Synopsis

**pamdepth** *newmaxval* [ *netpbmfile* ]

## Description

This program is part of **Netpbm** (1).

**pamdepth** reads a Netpbm image as input, scales all the pixel values, and writes out the image with the new maxval. Scaling the colors down to a smaller maxval will result in some loss of information.

This program works on multi-image streams.

Be careful of off-by-one errors when choosing the new maxval. For instance, if you want the color values to be five bits wide, use a maxval of 31, not 32.

One important use of **pamdepth** is to convert a new format 2-byte-per-sample PNM file to the older 1-byte-per-sample format. Before April 2000, essentially all raw (binary) format PNM files had a maxval less than 256 and one byte per sample, and many programs may rely on that. If you specify a *newmaxval* less than 256, the resulting file should be readable by any program that worked with PNM files before April 2000.

## See Also

**pnm** (1), **pam** (1), **[pnmquant](https://linux.die.net/man/1/pnmquant)** (1), **[ppmdither](https://linux.die.net/man/1/ppmdither)** (1) **[ppmbrighten](https://linux.die.net/man/1/ppmbrighten)** (1) **[pamfunc](https://linux.die.net/man/1/pamfunc)** (1)

## History

**pamdepth** was new in Netpbm 10.32 (February 2006). It replaced **pnmdepth** , by Jef Poskanzer. **pamdepth** is backward compatible with **pnmdepth** and adds the ability to process arbitrary PAM images and the ability to process multi-image input streams. **pnmdepth** handled only PNM images and ignored all but the the first in any stream.

## Referenced By

**[jpegtopnm](https://linux.die.net/man/1/jpegtopnm)** (1), **[pamarith](https://linux.die.net/man/1/pamarith)** (1), **[pamedge](https://linux.die.net/man/1/pamedge)** (1), **[pamendian](https://linux.die.net/man/1/pamendian)** (1), **[pamtohdiff](https://linux.die.net/man/1/pamtohdiff)** (1), **[pamtotiff](https://linux.die.net/man/1/pamtotiff)** (1), **[pgmtoppm](https://linux.die.net/man/1/pgmtoppm)** (1), **[pnmcolormap](https://linux.die.net/man/1/pnmcolormap)** (1), **[pnmdepth](https://linux.die.net/man/1/pnmdepth)** (1), **[pnmhisteq](https://linux.die.net/man/1/pnmhisteq)** (1), **[pnmremap](https://linux.die.net/man/1/pnmremap)** (1), **[ppmforge](https://linux.die.net/man/1/ppmforge)** (1), **[ppmntsc](https://linux.die.net/man/1/ppmntsc)** (1), **[ppmtopj](https://linux.die.net/man/1/ppmtopj)** (1), **[ppmtoxpm](https://linux.die.net/man/1/ppmtoxpm)** (1), **[xwdtopnm](https://linux.die.net/man/1/xwdtopnm)** (1)