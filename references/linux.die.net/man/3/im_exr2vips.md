---
title: im_exr2vips(3) - Linux man page
source: "https://linux.die.net/man/3/im_exr2vips"
---

# im_exr2vips(3) - Linux man page

## Name

im_exr2vips, im_exr2vips_header - convert OpenEXR images to VIPS format

## Synopsis

#include <vips/vips.h>

int im_exr2vips( const char *filename, IMAGE *out )

int im_exr2vips_header( const char *filename, IMAGE *out )

## Description

**im_exr2vips()** reads the OpenEXR image in filename, and writes the image out in VIPS format.

**im_png2vips_header()** reads just the header information from the OpenEXR file. You can't read any pixels!

## See Also

***im_isexr** (3)* , ***[im_vips2tiff](https://linux.die.net/man/3/im_vips2tiff)** (3)*

## Copyright

Hey, you want this? You have it!

## Referenced By

**[im_tile_cache](https://linux.die.net/man/3/im_tile_cache)** (3)