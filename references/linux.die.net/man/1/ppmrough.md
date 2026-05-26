---
title: ppmrough(1) - Linux man pageTemu
source: "https://linux.die.net/man/1/ppmrough"
---

# ppmrough(1) - Linux man page

## Name

ppmrough - create PPM image of two colors with a ragged border between them

## Synopsis

**ppmrough**

[ **-left** *pixels* ]

[ **-right** *pixels* ]

[ **-top** *pixels* ]

[ **-bottom** *pixels* ]

[ **-width** *pixels* ]

[ **-height** *pixels* ]

[ **-bg** *rgb:##/##/##* ]

[ **-fg** *rgb:##/##/##* ]

[ **-var** *pixels* ]

[ **-init** *seed* ]

[ **-verbose** ]

All options can be abbreviated to their shortest unique prefix. You may use two hyphens instead of one. You may separate an option name and its value with white space instead of an equals sign.

## Description

This program is part of **Netpbm** (1).

**ppmrough** generates a PPM image of the specified width, height, and colors. **ppmrough** tiles the image into semi-rectangular regions with a ragged borders between them. It calculates the fluctuations with the **rand()** standard C library function.

**ppmrough** writes the PPM image to Standard Output.

The maxval of the output image is 255 (You can change this with **pamdepth** ).

Use the options **-left** or **-right** , respectively, to make vertical borders, and **-top** or **-bottom** , respectively, to generate horizontal borders inside the image. Each of these options needs an integer value *pixels* that determines the average distance of the interior border to the related edge of the image. You may combine the **-left** , **-right** , **-top** , and **-bottom** options to generate an image with more than one border. The algorithm ensures that you can concatenate two images produced with the same (i.e. **-left** ) value without dislocations.

You specify the dimensions of the generated image with the **-width** and **-height** options.

Use the **-bg** and **-fg** options to set the background (margin) color and the foreground (interior) color, respectively. If you don't specify any of the **-left** , **-right** , **-top** , and **-bottom** options, all pixels are set to foreground color. The defaults are white foreground and black background.

Use the **-var** option to control the 'raggedness' of the border. The less its value is the smoother the border is. You can initialize the pseudo-random generator with the **-init** option.

You could use **ppmrough** with **ppmtopgm** to create a PGM alpha mask and use it to roughen up the edges of another image.

## Options

**-left** *pixels*

: Specifies the mean distance of the border from the left margin (default: no border).

**-right** *pixels*
: Specifies the mean distance of the border from the right margin (default: no border).

**-top** *pixels*
: Specifies the mean distance of the border from the top margin (default: no border).

**-bottom** *pixels*
: Specifies the mean distance of the border from the bottom margin (default: no border).

**-width** *pixels*
: Specifies the width of the image (default: 100).

**-height** *pixels*
: Specifies the height of the image (default: 100).

**-bg** *color*
: Background color. Specify this the same way you specify a color with **ppmmake** . Default is black.

**-fg** *color*
: Foreground color. Specify this the same way you specify a color with **ppmmake** . Default is white.

**-var** *pixels*
: Specifies the variance of the ragged border (default: 10). Must be a positive integer. Set *pixels* to 1 to get a straight border.

**-init** *seed*
: Use this option to initialize the pseudo-random number generator (the Standard C library **rand()** function) with *seed* .

**-verbose**
: Run **ppmrough** in verbose mode. It reports all parameters on Standard Error.

## See Also

**[ppmmake](https://linux.die.net/man/1/ppmmake)** (1), **[pnmcat](https://linux.die.net/man/1/pnmcat)** (1), **[ppmtopgm](https://linux.die.net/man/1/ppmtopgm)** (1), **ppm** (1),

## History

This program was added to Netpbm in Release 10.9 (September 2002).

## Author

Copyright © 2002 by Eckard Specht.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&Temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESECGiuow1JX6WIUyXrY8PxVM&pixel=true) ![img](https://mktimg.kwcdn.com/material-image/69e2422b-391c-4b9c-a936-a799d7839702.png) ">![](https://aimg.kwcdn.com/upload_aimg/material_res/da88290c-664e-470c-be68-ae9ef78ec406.png.slim.png) ![img](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![img](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSmE56sGmQ3pDx4w4eJEKhCWH4SdlyC3OVDiTbEByjEoAE9fSjq-tKb30s80XxZ2slciptvIX6U37XvnfSpocqex4nmFQ)