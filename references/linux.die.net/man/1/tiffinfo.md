---
title: "tiffinfo(1): print info about TIFF files - Linux man page"
source: "https://linux.die.net/man/1/tiffinfo"
---

# tiffinfo(1) - Linux man page

## Name

tiffinfo - print information about TIFF files

## Synopsis

**tiffinfo** [ *options* ] *input.tif ...*

## Description

*Tiffinfo* displays information about files created according to the Tag Image File Format, Revision 6.0. By default, the contents of each TIFF directory in each file is displayed, with the value of each tag shown symbolically (where sensible).

## Options

**-c**

Display the colormap and color/gray response curves, if present.

**-D**

In addition to displaying the directory tags, read and decompress all the data in each image (but not display it).

**-d**

In addition to displaying the directory tags, print each byte of decompressed data in hexadecimal.

**-j**

Display any JPEG -related tags that are present.

**-o**

Set the initial TIFF directory according to the specified file offset. The file offset may be specified using the usual C-style syntax; i.e. a leading ''0x'' for hexadecimal and a leading ''0'' for octal.

**-s**

Display the offsets and byte counts for each data strip in a directory.

**-z**

Enable strip chopping when reading image data.

**-#**

Set the initial TIFF directory to *#* .

## See Also

**[pal2rgb](https://linux.die.net/man/1/pal2rgb)** (1), **[tiffcp](https://linux.die.net/man/1/tiffcp)** (1), **[tiffcmp](https://linux.die.net/man/1/tiffcmp)** (1), **[tiffmedian](https://linux.die.net/man/1/tiffmedian)** (1), **libtiff** (3TIFF)

Libtiff library home page: **[http://www.remotesensing.org/libtiff/](http://www.remotesensing.org/libtiff/)**

## Referenced By

**[fax2tiff](https://linux.die.net/man/1/fax2tiff)** (1), **[gif2tiff](https://linux.die.net/man/1/gif2tiff)** (1), **[libtiff](https://linux.die.net/man/3/libtiff)** (3), **[ppm2tiff](https://linux.die.net/man/1/ppm2tiff)** (1), **[ras2tiff](https://linux.die.net/man/1/ras2tiff)** (1), **[rgb2ycbcr](https://linux.die.net/man/1/rgb2ycbcr)** (1), **[thumbnail](https://linux.die.net/man/1/thumbnail)** (1), **[tiff2bw](https://linux.die.net/man/1/tiff2bw)** (1), **[tiff2ps](https://linux.die.net/man/1/tiff2ps)** (1), **[tiffcrop](https://linux.die.net/man/1/tiffcrop)** (1), **[tiffdither](https://linux.die.net/man/1/tiffdither)** (1), **[tiffdump](https://linux.die.net/man/1/tiffdump)** (1), **[tiffset](https://linux.die.net/man/1/tiffset)** (1), **[tiffsplit](https://linux.die.net/man/1/tiffsplit)** (1)