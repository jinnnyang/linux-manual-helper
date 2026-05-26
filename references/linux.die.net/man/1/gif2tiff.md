---
title: gif2tiff(1) - Linux man page
source: "https://linux.die.net/man/1/gif2tiff"
---

# gif2tiff(1) - Linux man page

## Name

gif2tiff - create a TIFF file from a GIF87 format image file

## Synopsis

**gif2tiff** [ *options* ] *input.gif output.tif*

## Description

*Gif2tiff* converts a file in the GIF87 format to TIFF. The TIFF image is created as a palette image, with samples compressed with the Lempel-Ziv & Welch algorithm ( *Compression* =5). These characteristics can overridden, or explicitly specified with the options described below.

## Options

**-c**

Specify a compression scheme to use when writing image data: **-c none** for no compression, **-c packbits** for the PackBits compression algorithm, **-c zip** for the Deflate compression algorithm, and **-c lzw** for Lempel-Ziv & Welch (the default).

**-r**

Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.

## Notes

The program is based on Paul Haeberli's *fromgif* program which, in turn, is based on Marcel J.E. Mol's GIF reader.

## Bugs

Should have more options to control output format.

## See Also

**[pal2rgb](https://linux.die.net/man/1/pal2rgb)** (1), **[tiffinfo](https://linux.die.net/man/1/tiffinfo)** (1), **[tiffcp](https://linux.die.net/man/1/tiffcp)** (1), **[tiffmedian](https://linux.die.net/man/1/tiffmedian)** (1), **[libtiff](https://linux.die.net/man/3/libtiff)** (3)

Libtiff library home page: **[http://www.remotesensing.org/libtiff/](http://www.remotesensing.org/libtiff/)**

## Referenced By

**[bmp2tiff](https://linux.die.net/man/1/bmp2tiff)** (1)