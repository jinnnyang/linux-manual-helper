---
title: y4munsharp(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/y4munsharp"
---

# y4munsharp(1) - Linux man page

## Name

y4munsharp - Unsharp filter for YUV4MPEG2 streams

## Synopsis

**y4munsharp** [ *options* ]

## Description

**y4munsharp** is an implementation of the GIMP unsharp filter for YUV4MPEG2 streams. The usual 3 parameters for unshap mask processing (radius, amount and threshold) are specified on the command line. By default only the Y' (luma) component is processed although processing of the CbCr (chroma) may be requested by a commandline option. Output must be either to a pipe or a file, leaving stdout as a terminal will elicit an error and the program will exit.

## Options

**y4munsharp** accepts the following options:

**-v** *num*
: Set verbosity level (0 = quiet, 1 = normal, 2 = debug) (default: 1)

**-h**

Print a suage summary and exit
**-L** *radius,amount,threshold*
: Y' (luma) unsharp parameters. The *radius* and *amount" arguments are floating point numbers. The threshold argument is an integer. (default: 3.0,0.3,4)* **-C** *radius,amount,threshold* CbCr (chroma) unsharp parameters. The chroma is not processed unless this option is given. Arguments are the same type as for the -L option above. (default: none)

**-N**

Filtering can produce output outside the 16 to 240 range for Y' and 16 to 235 for CbCr. By default values outside the legal range are clipped/cored (values over 240 for Y' are set to 240 for example). Using **-N** the limits 0 and 255 are used instead.

## Examples

A mild setting:

```
y4munsharp -L 2.0,0.3,0

An aggressive setting:
y4munsharp -L 5.0,0.5,0
```

## Notes

The radius, amount, threshold parameters have the same meaning as the GIMP's unsharp plugin. This means you can use the GIMP on selected frame still images to determine suitable settings for **y4munsharp** . The key thing to remember is to be subtle - you just barely want to notice the sharpening effect. If the effect is obvious ("jumps out at you") then the parameters are set too aggressively.

The chroma is not processed for a several reasons: 1) The eye is much more sensitive to changes in brightness, 2) the chroma is usually subsampled and doesn't contribute much to the perceived sharpness of an image - so not processing the chroma provides a boost in speed of processing the image, and 3) possible artifacting - changes in Y' just make an image brighter/darker but changes in Cb or Cr can change colors and possibly lead to shifts in hue. Use the **-C** option to enable processing of the chroma planes.

## Bugs

Only the 3 plane YUV4MPEG2 formats are supported.

Only progressive, top field first or bottom field first interlaced streams are handled. The mixed interlaced stream format is not supported.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGXyMiWqvRPtpP5k3AGRR_k&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/469a315ffbe74599974f3c4bef31e538-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQhQ704P-1LHGhaUzugehMYFN0Sn9fCkrL6jANQ6qO3DqP1pbMrjAUBGWZTZnlL_ZcqfWz7n09VB7MNWNCpYJyRfG_cHw)