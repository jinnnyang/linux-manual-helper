---
title: bmp2tiff(1) - Linux man page
source: "https://linux.die.net/man/1/bmp2tiff"
---

# bmp2tiff(1) - Linux man page

## Name

bmp2tiff - create a TIFF file from a Microsoft Windows Device Independent Bitmap image file

## Synopsis

**bmp2tiff** [ *options* ] *input.bmp* [ *input2.bmp ...* ] *output.tiff*

## Description

*bmp2tiff* converts a Microsoft Windows Device Independent Bitmap image file to TIFF. If several input BMP files are being specified the multipage TIFF output file will be created. By default, the TIFF image is created with data samples packed ( *PlanarConfiguration* =1), compressed with the PackBits algorithm ( *Compression* =32773), and with each strip no more than 8 kilobytes. These characteristics can overridden, or explicitly specified with the options described below.

## Options

**-c**

Specify a compression scheme to use when writing image data: **-c none** for no compression, **-c packbits** for the PackBits compression algorithm (the default), **-c jpeg** for the baseline JPEG compression algorithm, **-c zip** for the Deflate compression algorithm, and **-c lzw** for Lempel-Ziv & Welch.

**-r** *number*

: Write data with a specified number of rows per strip; by default the number of rows/strip is selected so that each strip is approximately 8 kilobytes.

## See Also

**[gif2tiff](https://linux.die.net/man/1/gif2tiff)** (1), **[pal2rgb](https://linux.die.net/man/1/pal2rgb)** (1), **[ppm2tiff](https://linux.die.net/man/1/ppm2tiff)** (1), **[raw2tiff](https://linux.die.net/man/1/raw2tiff)** (1), **[ras2tiff](https://linux.die.net/man/1/ras2tiff)** (1), **sgi2tiff** (1), **libtiff** (3TIFF)

Libtiff library home page: **[http://www.remotesensing.org/libtiff/](http://www.remotesensing.org/libtiff/)**