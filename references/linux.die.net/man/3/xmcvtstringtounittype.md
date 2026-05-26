---
title: xmcvtstringtounittype(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/xmcvtstringtounittype"
---

# xmcvtstringtounittype(3) - Linux man page

## Name

**XmCvtStringToUnitType** - A function that converts a string to a unit-type value

## Synopsis

```
#include <Xm/Xm.h>
 void XmCvtStringToUnitType (
 XrmValuePtr args ,
 Cardinal * num_args ,
 XrmValue * from_val ,
 XrmValue * to_val );
```

## Description

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJN7WbDWK3W58S5rMkLcywc&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/0801fb79-b14c-493d-af8e-fb59fde4a239.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

**XmCvtStringToUnitType** converts a string to a unit type. Refer to the reference pages for **XmGadget** , **XmManager** , or **XmPrimitive** for a description of the valid unit types. Use of this function as a resource converter is obsolete. It has been replaced by a new resource converter that uses the RepType facility.

*args*

Specifies a list of additional **XrmValue** arguments to the converter if additional context is needed to perform the conversion. For example, the string-to-font converter needs the widget's screen and the string-to-pixel converter needs the widget's screen and color map. This argument is often NULL.

*num_args*

Specifies the number of additional **XrmValue** arguments. This argument is often zero.

*from_val*

Specifies the value to convert

*to_val*

Specifies the descriptor to use to return the converted value

## Related

**[xmgadget](https://linux.die.net/man/3/xmgadget)** (3), **[xmmanager](https://linux.die.net/man/3/xmmanager)** (3), and **[xmprimitive](https://linux.die.net/man/3/xmprimitive)** (3).