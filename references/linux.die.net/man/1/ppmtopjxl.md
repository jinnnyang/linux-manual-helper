---
title: ppmtopjxl(1) - Linux man pagetemu
source: "https://linux.die.net/man/1/ppmtopjxl"
---

# ppmtopjxl(1) - Linux man page

## Name

ppmtopjxl - convert a PPM image to an HP PaintJet XL PCL file

## Synopsis

ppmtopjxl [ **-nopack** ] [ **-gamma** *n* ] [ **-presentation** ] [ **-dark** ] [ **-diffuse** ] [ **-cluster** ] [ **-dither** ] [ **-xshift** *s* ] [ **-yshift** *s* ] [ **-xshift** *s* ] [ **-yshift** *s* ] [{ **-xsize** | **-width** | **-xscale** } *s* ] [{ **-ysize** | **-height** | **-yscale** } *s* ] [ *ppmfile* ]

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEb5WP0EA_hiOpLHfL3SY-M&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQnOOiCZgr1JnuI-SG_G4zcyr7bT0Rrs4RV1xzINKVwWP6ma_y_8knDfUQOgyht_A-ajYhZfzXg5OShljpdDxO3FfblTA)

This program is part of **Netpbm** (1).

**ppmtopjxl** reads a PPM image as input and produces a PCL file suitable for printing on an HP PaintJet XL printer as output.

The generated file is not suitable for printing on a normal PrintJet printer. The **-nopack** option generates a file which does not use the normal TIFF 4.0 compression method. This file might be printable on a normal PaintJet printer (not an XL).

The **-gamma** option sets the gamma correction for the image. The useful range for the PaintJet XL is approximately 0.6 to 1.5.

You an alter the rendering algorithm used for images with the **-dither, -cluster,** and **-diffuse** options. These options select ordered dithering, clustered ordered dithering, or error diffusion respectively. You can use the **-dark** option to enhance images with a dark background when they are reduced in size. The **-presentation** option turns on presentation mode, in which two passes are made over the paper to increase ink density. You should use this only for images where quality is critical.

You can resize the image by setting the **-xsize** and **-ysize** options. The parameter to either of these options is interpreted as the number of dots to set the width or height to, but you may append an optional dimension of ' **pt** ' (points), ' **dp** ' (decipoints), ' **in** ' (inches), or ' **cm** ' (centimetres). If you specify only one dimension, **ppmtopjxl** will scale the other one appropriately.

The options **-width** and **-height** are synonyms of **-xsize** and **-ysize.**

You can alternatively use the **-xscale** and **-yscale** options to scale the image by a simple factor.

You can shift the image on the page with the **-xshift** and **-yshift** options. These move the image the specified dimensions right and down.

## See Also

**ppm** (1)

## Author

Angus Duggan

## Referenced By

**[pnmtopclxl](https://linux.die.net/man/1/pnmtopclxl)** (1)