---
title: "im_lab2labs(3): pack/unpack LABPACK images - Linux man pagetemu"
source: "https://linux.die.net/man/3/im_lab2labs"
---

# im_lab2labs(3) - Linux man page

## Name

im_LabQ2Lab, im_Lab2LabQ, im_LabQ2LabS, im_LabS2LabQ, im_Lab2LabS, im_LabS2Lab - pack and unpack LABPACK images.

## Synopsis

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAPJjDLqCEiu-tNUnLw-UXY&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ3knuxle65b__0g9k1_tlaPfIDUlSvANZAPRyJixMANEQBPTg7_cFFJElZNGh9QORHX0dzaH8oIQRMlHQ-INHDR6ryVQ) #include <vips/vips.h>  
#include <vips/colour.h>

int im_LabQ2Lab(in, out)  
IMAGE *in, *out;

int im_Lab2LabQ(in, out)  
IMAGE *in, *out;

int im_Lab2LabS(in, out)  
IMAGE *in, *out;

int im_LabS2LabQ(in, out)  
IMAGE *in, *out;

int im_LabS2Lab(in, out)  
IMAGE *in, *out;

int im_LabQ2LabS(in, out)  
IMAGE *in, *out;

## Description

These functions pack and unpack LAB images.

LabQ is Lab packed in to 4 unsigned chars, with the Coding field set to LABPACK. It counts as a coded type, since most operations will not give the correct result on an image of this type. This is the MARC image type. Bits are allocated as 10 for L and 11 for each of a and b. The first three bytes contain the 8 most significant bits of Lab respectively, the final byte has 2/3/3 bits (MSB on left) of Lab respectively.

im_LabQ2Lab() and im_Lab2LabQ() convert LABPACK images to three band float images, scaled to look sensible to humans. This is the most convenient LAB format for development work, but is rather slow.

im_LabQ2LabS() and im_LabS2LabQ() convert LABPACK to and from three band signed short images. L is shifted and masked to be in the range [0,32767], a and b are shifted and masked to lie in [-32768,32767]. This is the best computational LAB format, combining precision and speed. Programs such as ***conv** (1X)* and ***similarity** (1X)* , which can operate directly on LABPACK images, unpack to LabS for computation.

## Return Value

The functions return 0 on success and -1 on error.

## See Also

***[im_col_xyz2rgb](https://linux.die.net/man/3/im_col_xyz2rgb)** (3)* , ***[im_de_fromdisp](https://linux.die.net/man/3/im_de_fromdisp)** (3)* , ***[im_xyz2disp](https://linux.die.net/man/3/im_xyz2disp)** (3)* .

## Copyright

National Gallery, 1990 - 1993

## Author

J. Cupitt - 21/7/93