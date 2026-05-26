---
title: im_vips2ppm(3) - Linux man page
source: "https://linux.die.net/man/3/im_vips2ppm"
---

# im_vips2ppm(3) - Linux man page

## Name

im_ppm2vips, im_ppm2vips_header, im_vips2ppm - convert PPM/PGM/PBM images to and from VIPS format

## Synopsis

#include <vips/vips.h>

int im_ppm2vips( const char *filename, IMAGE *out )

int im_ppm2vips_header( const char *filename, IMAGE *out )

int im_vips2ppm( IMAGE *in, const char *filename )

## Description

**im_ppm2vips()** reads the PPM/PGM/PBM image in filename, and writes the image out in VIPS format. It can read 1, 8, 16 and 32 bit images, colour or monochrome, stored in binary or in ASCII. One bit images become 8 bit VIPS images, with 0 and 255 for 0 and 1.

**im_ppm2vips_header()** reads the just the header of the image into the VIPS image. You can't read any pixels!

**im_vips2ppm()** writes the VIPS image to the named file in PPM format. It can write 8, 16 or 32 bit integer images, colour or monochrome, stored as binary or ASCII. Images of more than 8 bits can only be stored in ASCII.

The storage format is indicated by a filename extension.

im_vips2ppm( im, "fred.ppm:ascii" )

will write to "fred.ppm" in ascii format. The default is binary.

## See Also

***[im_isppm](https://linux.die.net/man/3/im_isppm)** (3)*

## Copyright

Hey, you want this? You have it!

## Referenced By

**[batch_crop](https://linux.die.net/man/1/batch_crop)** (1), **[batch_image_convert](https://linux.die.net/man/1/batch_image_convert)** (1), **[im_open](https://linux.die.net/man/3/im_open)** (3)