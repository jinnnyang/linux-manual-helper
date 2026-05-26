---
title: im_mpercent(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/im_mpercent"
---

# im_mpercent(3) - Linux man page

## Name

im_mpercent - find threshold corresponding to a percentage of an image values

## Synopsis

#include <vips/vips.h>

int im_mpercent( in, percent, thresh )  
IMAGE *in;  
int percent;  
int *thresh;

## Description

im_mpercent() returns (through the thresh parameter) the threshold above which there are percent values of the input image. If for example percent=.1, the number of pels of the input image with values greater than the returned int will correspond to 10% of all pels of the image.

The function is applied on one band FMTUCHAR images only. It can be used in order to threshold the scaled result of a filtering operation.

## Return Value

The function returns 0 on success and -1 on error.

## See Also

***[im_conv](https://linux.die.net/man/3/im_conv)** (3)* , ***[im_zerox](https://linux.die.net/man/3/im_zerox)** (3)* .

## Copyright

N. Dessipris

## Author

N. Dessipris - 14/05/1991 '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEETbgYGT-twt23LKi_jCyWI&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTBYjoY52xvYngasXFA3VYR_WLy2j2VTUSZ6KWR3UG_pl0GSDRVKH74qCbivKAyGE8z2CZF_fFk1-pYiSlu9bXTEeGJnQ)