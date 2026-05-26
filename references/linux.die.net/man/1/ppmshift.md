---
title: ppmshift(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/ppmshift"
---

# ppmshift(1) - Linux man page

## Name

ppmshift - shift lines of a PPM image left or right by a random amount

## Synopsis

**ppmshift** *shift* [ *ppmfile* ]

## Description

This program is part of **Netpbm** (1).

**ppmshift** reads a PPM image as input. Shifts every row of image data to the left or right by a random amount, within a range of *shift* pixels. The random distribution is uniform, centered at zero movement.

The randomness in the image is limited before Netpbm 10.37 (December 2006) -- if you run the program twice in the same second, you may get identical output.

This is another one of those effects I intended to use for MPEG tests. Unfortunately, this program will not help me here - it creates too random patterns to be used for animations. Still, it might give interesting results on still images.

## Example

Check this out: Save your favourite model's picture from something like alt.binaries.pictures.supermodels (ok, or from any other picture source), convert it to ppm, and process it e.g. like this, assuming the picture is 800x600 pixels:

```
#take the upper half, and leave it like it is
 pamcut -top=0 -width=800 -height=300 cs.ppm >upper.ppm

#take the lower half, flip it upside down, dim it and distort it a little
 pamcut -top=300 -width=800 -height=300 cs.ppm | \
     pamflip -topbottom | \
     ppmdim 0.7 | \
     ppmshift 10 >lower.ppm

#and concatenate the two pieces
 pnmcat -topbottom upper.ppm lower.ppm >newpic.ppm
```

The resulting picture looks like the image being reflected on a water surface with slight ripples.

## See Also

**ppm** (1), **[pamcut](https://linux.die.net/man/1/pamcut)** (1), **[pamflip](https://linux.die.net/man/1/pamflip)** (1), **[ppmdim](https://linux.die.net/man/1/ppmdim)** (1), **[pnmcat](https://linux.die.net/man/1/pnmcat)** (1)

## Author

Copyright © 1993 by Frank Neumann

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECGiuow1JX6WIUyXrY8PxVM&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRFGEZiEwv1cVeIHEUyR-O5oRtKVIftEzYm0Dh9Q7fAivONvn2CB5fXAGx7rdc3uFsoF9ASOyUsBqfREykHHsZgifY0ew)