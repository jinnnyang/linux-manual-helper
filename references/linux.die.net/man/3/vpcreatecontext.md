---
title: vpcreatecontext(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/vpcreatecontext"
---

# vpcreatecontext(3) - Linux man page

## Name

vpCreateContext, vpDestroyContext - create/destroy a rendering context

## Synopsis

#include <volpack.h>

vpContext *

**vpCreateContext()**
void
**vpDestroyContext(vpc)**
: vpContext * *vpc;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

## Description

**vpCreateContext** returns a handle for a new rendering context. It contains default values for most of the rendering parameters.

**vpDestroyContext** destroys a rendering context and frees the associated memory. Only data structures allocated by the library are freed; application-defined data structures that are referenced in the rendering context through a pointer are not freed (e.g. arrays of volume data and shading lookup tables). The application is responsible for keeping track of such data structures and freeing them when appropriate.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3)

## Referenced By

**[vpclassifyscalars](https://linux.die.net/man/3/vpclassifyscalars)** (3), **[vpclassifyscanline](https://linux.die.net/man/3/vpclassifyscanline)** (3), **[vpclassifyvolume](https://linux.die.net/man/3/vpclassifyvolume)** (3), **[vpcreateminmaxoctree](https://linux.die.net/man/3/vpcreateminmaxoctree)** (3), **[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3), **[vpenable](https://linux.die.net/man/3/vpenable)** (3), **[vpextract](https://linux.die.net/man/3/vpextract)** (3), **[vpgeterror](https://linux.die.net/man/3/vpgeterror)** (3), **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3), **[vpgetlight](https://linux.die.net/man/3/vpgetlight)** (3), **[vpgetmaterial](https://linux.die.net/man/3/vpgetmaterial)** (3), **[vpgetmatrix](https://linux.die.net/man/3/vpgetmatrix)** (3), **[vpgettimer](https://linux.die.net/man/3/vpgettimer)** (3), **[vpidentitymatrix](https://linux.die.net/man/3/vpidentitymatrix)** (3), **[vploadrawvolume](https://linux.die.net/man/3/vploadrawvolume)** (3), **[vpmultmatrix](https://linux.die.net/man/3/vpmultmatrix)** (3), **[vpoctreemask](https://linux.die.net/man/3/vpoctreemask)** (3), **[vprenderrawvolume](https://linux.die.net/man/3/vprenderrawvolume)** (3), **[vprotate](https://linux.die.net/man/3/vprotate)** (3), **[vpscale](https://linux.die.net/man/3/vpscale)** (3), **[vpscanlinenormals](https://linux.die.net/man/3/vpscanlinenormals)** (3), **[vpsetcallback](https://linux.die.net/man/3/vpsetcallback)** (3), **[vpsetclassifiertable](https://linux.die.net/man/3/vpsetclassifiertable)** (3), **[vpsetclientdata](https://linux.die.net/man/3/vpsetclientdata)** (3), **[vpsetdebug](https://linux.die.net/man/3/vpsetdebug)** (3), **[vpsetdepthcueing](https://linux.die.net/man/3/vpsetdepthcueing)** (3), **[vpseti](https://linux.die.net/man/3/vpseti)** (3), **[vpsetimage](https://linux.die.net/man/3/vpsetimage)** (3), **[vpsetlight](https://linux.die.net/man/3/vpsetlight)** (3), **[vpsetlookupshader](https://linux.die.net/man/3/vpsetlookupshader)** (3), **[vpsetmaterial](https://linux.die.net/man/3/vpsetmaterial)** (3), **[vpsetmatrix](https://linux.die.net/man/3/vpsetmatrix)** (3), **[vpsetrawvoxels](https://linux.die.net/man/3/vpsetrawvoxels)** (3), **[vpsetshadowlookupshader](https://linux.die.net/man/3/vpsetshadowlookupshader)** (3), **[vpsetvolumesize](https://linux.die.net/man/3/vpsetvolumesize)** (3), **[vpsetvoxelfield](https://linux.die.net/man/3/vpsetvoxelfield)** (3), **[vpsetvoxelsize](https://linux.die.net/man/3/vpsetvoxelsize)** (3), **[vpshadetable](https://linux.die.net/man/3/vpshadetable)** (3), **[vpstorerawvolume](https://linux.die.net/man/3/vpstorerawvolume)** (3), **[vptranslate](https://linux.die.net/man/3/vptranslate)** (3), **[vptranspose](https://linux.die.net/man/3/vptranspose)** (3), **[vpvolumenormals](https://linux.die.net/man/3/vpvolumenormals)** (3), **[vpwindow](https://linux.die.net/man/3/vpwindow)** (3), **[vpwindowphigs](https://linux.die.net/man/3/vpwindowphigs)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEErlvCX-zwicblI2aDIRljM&pixel=true) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/04f1e29ce2064f15827e87a22be0574c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRQMlTjhyrQs-v9rCFkycwxpDyTQVem3M88e-KL6vrQep9Aj8_j62HID8YkykgMAYHoTUJA_7LnI1IbuZK4naQeY-ePDA)