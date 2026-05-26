---
title: "xtconvert(3): invoke resource converters - Linux man pagetemu"
source: "https://linux.die.net/man/3/xtconvert"
---

# xtconvert(3) - Linux man page

## Name

XtConvert, XtDirectConvert - invoke resource converters

## Syntax

void XtConvert(Widget *w* , String *from_type* , XrmValuePtr *from* , String *to_type* , XrmValuePtr *to_return* );

void XtDirectConvert(XtConverter *converter* , XrmValuePtr *args* , Cardinal *num_args* , XrmValuePtr *from* , XrmValuePtr *to_return* );

## Arguments

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDm70dn8fHio--ScHKyPAAs&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRv3M9Y7dRsVM6jnfs4Ae8rbzv8UyCbu6-ZlLOwBmc9qpNQSQWgWwGU77aGlWjwTqBGu76d81dS5FRvgpzlTO-nUMLtLQ)

*args*

Specifies the argument list that contains the additional arguments needed to perform the conversion (often NULL).

*converter*

Specifies the conversion procedure that is to be called.

*from*

Specifies the value to be converted.

*from_type*

Specifies the source type.

*num_args*

Specifies the number of additional arguments (often zero).

*to_type*

Specifies the destination type.

*to_return*

Returns the converted value.

*w*

Specifies the widget to use for additional arguments (if any are needed).

## Description

The *XtConvert* function looks up the type converter registered to convert from_type to to_type, computes any additional arguments needed, and then calls *XtDirectConvert* . *XtConvert* has been replaced by *XtConvertAndStore* .

The *XtDirectConvert* function looks in the converter cache to see if this conversion procedure has been called with the specified arguments. If so, it returns a descriptor for information stored in the cache; otherwise, it calls the converter and enters the result in the cache.

Before calling the specified converter, *XtDirectConvert* sets the return value size to zero and the return value address to NULL. To determine if the conversion was successful, the client should check to_return.address for non-NULL. *XtDirectConvert* has been replaced by *XtCallConverter* .

## See Also

**[xtappaddconverter](https://linux.die.net/man/3/xtappaddconverter)** (3), **[xtstringconversionwarning](https://linux.die.net/man/3/xtstringconversionwarning)** (3), **[xtconvertandstore](https://linux.die.net/man/3/xtconvertandstore)** (3), **[xtcallconverter](https://linux.die.net/man/3/xtcallconverter)** (3) *  
X Toolkit Intrinsics - C Language Interface  
Xlib - C Language X Interface*