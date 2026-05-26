---
title: im_histcum(3) - Linux man pagetemutemu
source: "https://linux.die.net/man/3/im_histcum"
---

# im_histcum(3) - Linux man page

## Name

im_histcum, im_histeq, im_histgr, im_histnD, im_histnorm, im_histspec, im_identity, im_identity_ushort, im_ismonotonic - create, display and process histograms or luts

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPja8WJOhar6DG-S0jVlTVk&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSRE65GGjHE3fwlPWAyFvAHB5w39zsEGpAUsG-lEhGdyW66plnZmfHRlc9RIlq7rTVhj9FL-7mHoQ9MfHISJGvtaqHQlQ) #include <vips/vips.h>

int im_histgr( in, out, bandno )  
IMAGE *in, *out;  
int bandno;

int im_histnD( in, out, bins )  
IMAGE *in, *out;  
int bins;

int im_histcum(hist, lut)  
IMAGE *hist, *lut;

int im_histnorm(hist, lut)  
IMAGE *hist, *lut;

int im_histeq(hist, lut)  
IMAGE *hist, *lut;

int im_histspec(histin, histref, lut)  
IMAGE *histin, *histref, *lut;

int im_identity(lut, bands)  
IMAGE *lut;  
int bands;

int im_identity_ushort(lut, bands, sz)  
IMAGE *lut;  
int bands;  
int sz;

int im_ismonotonic( IMAGE *lut, int *out )

## Description

*****im_histgr** (3)*** writes the histogram of image in to image out. If bandno is -1, then out will have the same number of bands as in, and each band of out will have the histogram of the corresponding band of in. Otherwise, bandno selects the band of the image for which the histogram will be found, numbering from zero.

Image in may be either FMTUCHAR or FMTUSHORT. If in is uchar, then out will have 256 elements, one for each possible pixel value. If in is ushort, then *****im_histgr** (3)*** finds the maximum of in, and outputs a histogram with max + 1 elements.

For example, suppose you have an image from a 12-bit camera, where each pixel is in the range [0,4095]. Calling *****im_histgr** (3)*** for this image will make a histogram with at most 4096 elements. If the histogram is smaller than this, then it means that the right hand end of the histogram was all zero, and has not been generated.

Also check *****im_histnD** (3)*** below for another way to make histograms.

*****im_histnD** (3)*** makes a n-dimensional histogram from an n-band image (1, 2 and 3 bands only). Because 3D histograms can get very large very quickly, the **bins** parameter sets the length of each dimension, that is, the number of bins the possible numeric range of the image is divided into.

Unsigned 8 and 16 bit images only.

Use *****[im_histplot](https://linux.die.net/man/3/im_histplot)** (3)*** to graph the histogram for visualisation. See the separate manpage.

*****im_histcum** (3)*** forms a cumulative histogram. It works for any unsigned integer format.

*****im_histnorm** (3)*** normalises a histogram. The maximum histogram value becomes equal to the number of pixels in the histogram. In effect, the histogram becomes 'square'. Each channel is normalised separately.

*****im_histeq** (3)*** takes as input a histogram held by the IMAGE descriptor hist and creates an unsigned char look up table (held by the IMAGE descriptor lut) which when applied on the original image, (with histogram held by hist) histogram equalises it. Histogram equalisation is carried out for each band of hist individually.

*****im_histspec** (3)*** creates a lut for transforming an image with histogram held by histin according to the pdf (probability density function) of a reference image with histogram held by histref. histin and histref should have the same number of bands.

*****im_identity** (3)*** creates an look-up-table with Xsize=256, Ysize=1, Bands=bands, Bbits=BBBYTE, BandFmt=FMTUCHAR, Type=LUT, which is held by the IMAGE descriptor lut. The created image consist a bands linear (ramp) lut and is the basis for building look-up tables.

*****im_identity_ushort** (3)*** creates an look-up-table with Xsize=sz, Ysize=1, Bands=bands, Bbits=BBSHORT, BandFmt=FMTUSHORT, Type=LUT, which is held by the IMAGE descriptor lut. The created image consist of a linear (ramp) lut and is the basis for building look-up tables.

*****im_ismonotonic** (3)*** sets out to non-zero if the look-up table (or histogram) in lut is monotonic, that is, if it's slope is always >0.

## Return Value

All functions return 0 on success and -1 on error.

## See Also

***[im_hist](https://linux.die.net/man/3/im_hist)** (3)* , ***[im_hsp](https://linux.die.net/man/3/im_hsp)** (3)* , ***[im_heq](https://linux.die.net/man/3/im_heq)** (3)* , ***[im_maplut](https://linux.die.net/man/3/im_maplut)** (3)* , ***[im_tone_map](https://linux.die.net/man/3/im_tone_map)** (3)* , ***[im_histplot](https://linux.die.net/man/3/im_histplot)** (3)* .

## Copyright

The National Gallery and Birkbeck College, 1991 - 1994. '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPja8WJOhar6DG-S0jVlTVk&pixel=true) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTlpCnrnGZLeIXupH49TjRDM0vFvHQwrz7H-wN-gKQBk0o3sLgGctFLaSeaefVELC4z4KDVx0GbjiAs2goQnrcqp-R1hw)