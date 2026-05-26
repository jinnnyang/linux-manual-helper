---
title: im_vips2png(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/im_vips2png"
---

# im_vips2png(3) - Linux man page

## Name

im_png2vips, im_png2vips_header, im_png2vips - convert PNG images to and from VIPS format

## Synopsis

#include <vips/vips.h>

int im_png2vips( const char *filename, IMAGE *out )

int im_png2vips_header( const char *filename, IMAGE *out )

int im_vips2png( IMAGE *in, const char *filename )

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIr8_qhjDXVBJ4n6EudZefc&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTJRYDKXkN-m57RcEtzKR6j8ALkut2pax5V5GWDvRltx8lOPc8d5kQ0JmGGKYl4_jirn6QqHZkIP_f-WU-_pL6JGnOW_Q) **im_png2vips()** reads the png image in filename, and writes the image out in VIPS format.

**im_png2vips_header()** reads just the header information from the PNG file. You can't read any pixels!

**im_vips2png()** reads the image in and writes a PNG file to the specified filename. The filename may include an optional mode string, following a ':' character, which you can use to specify compression and interlace.

The mode string has the following syntax:

<compression>,<interlace>

where <compression> is an integer between 0 and 9 specifying the amount of compression (6 is the default), and <interlace> is 0 for no interlace (this is the default) and 1 for ADAM7 interlace.

Beware that writing an interlaced image is potentially up to 7 times slower than writing a non-interlaced image.

The image is automatically converted to RGB or Monochrome (with an optional alpha channel) before saving.

## Examples

The call:

im_vips2png fred.v fred.png

Writes a compression 6, uninterlaced PNG image.

im_vips2png fred.v fred.tif:,1

Writes an interlaced image.

## See Also

***[im_ispng](https://linux.die.net/man/3/im_ispng)** (3)* , ***[im_vips2tiff](https://linux.die.net/man/3/im_vips2tiff)** (3)*

## Copyright

Hey, you want this? You have it!

## Referenced By

**[batch_crop](https://linux.die.net/man/1/batch_crop)** (1), **[batch_image_convert](https://linux.die.net/man/1/batch_image_convert)** (1), **[im_open](https://linux.die.net/man/3/im_open)** (3)