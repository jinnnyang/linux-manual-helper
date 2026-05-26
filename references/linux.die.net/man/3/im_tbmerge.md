---
title: im_tbmerge(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/im_tbmerge"
---

# im_tbmerge(3) - Linux man page

## Name

im_lrmerge, im_tbmerge, im_lrsmerge, im_tbsmerge, im_lrmergeb, im_tbmergeb - merges two images with a given dx and dy

## Synopsis

#include <vips/vips.h>

int im_lrmerge( ref, sec, out, dx, dy, mwidth )  
IMAGE *ref, *sec, *out;  
int dx, dy;  
int mwidth;

int im_tbmerge( ref, sec, out, dx, dy, mwidth )  
IMAGE *ref, *sec, *out;  
int dx, dy;  
int mwidth;

## Description

im_lrmerge() and im_tbmerge() merge the images held by the image descriptors reference and secondary (ref and sec) according to the values dx and dy. dx and dy give the displacement of sec relative to ref. The result is written on the image descriptor out. The program carries out a smooth merge using a raised cosine function. Both work for any image type, including LABPACK.

The functions treat pixels with the value zero as "transparent", that is, zero pixels in the overlap area do not contribute to the merge. This makes it possible to join non-rectangular images.

The "mwidth" parameter limits the maximum width (or height) of the blend area. A value of "-1" means "unlimited". All other negative values are errors.

## Return Value

Both functions return 0 on success and -1 on error.

## See Also

***[im_lrmosaic](https://linux.die.net/man/3/im_lrmosaic)** (3)* , ***[im_tbmosaic](https://linux.die.net/man/3/im_tbmosaic)** (3)* , ***[im_match_linear](https://linux.die.net/man/3/im_match_linear)** (3)* . '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPja8WJOhar6DG-S0jVlTVk&pixel=true) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ca66420c-10ac-4a1b-9817-b621a9af084b.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQUkmX8uOHuIieXSBEPemU_RQJdPwoGKgg-Bz3fdkAxWWeGOzYJDilaTnBjPkTZhtOSy6dvD1tBA_2fEDLn2Gs1aolwiw)