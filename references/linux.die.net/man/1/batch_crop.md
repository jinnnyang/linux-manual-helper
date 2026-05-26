---
title: "batch_crop(1): crop set of images - Linux man page"
source: "https://linux.die.net/man/1/batch_crop"
---

# batch_crop(1) - Linux man page

## Name

batch_crop - crop a set of images

## Synopsis

**batch_crop left top width height image1 image2 ...**

## Description

The area defined by the rectangle left, top, width, height is cropped out of each of the images and saved in a file of the same name, but prefixed by "crop_".

For example:

batch_crop 10 10 100 100 fred.jpg jim.png

will make two images, crop_fred.jpg and crop_jim.png, each of 100 by 100 pixels, taken from the corresponding input images.

## Return Value

returns 0 on success and non-zero on error.

## See Also

***[header](https://linux.die.net/man/1/header)** (1)* , ***[im_vips2tiff](https://linux.die.net/man/3/im_vips2tiff)** (3)* , ***[im_vips2jpeg](https://linux.die.net/man/3/im_vips2jpeg)** (3)* , ***[im_vips2png](https://linux.die.net/man/3/im_vips2png)** (3)* , ***[im_vips2ppm](https://linux.die.net/man/3/im_vips2ppm)** (3)*