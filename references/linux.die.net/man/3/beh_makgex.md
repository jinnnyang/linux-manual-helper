---
title: beh_makgex(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/beh_makgex"
---

# beh_makgex(3) - Linux man page

## Name

**beh_makgex** - create a GEX for each expression in a description

## Synopsys

```
void beh_makgex (fig_pnt)
struct befig *fig_pnt;
```

## Parameters

*fig_pnt*

pointer of the BEFIG structure

## Description

**beh_makgex()** reads a whole behavioral description (a BEFIG) and creates a GEX for each expression present in the description. A GEX is a structure able to represents binary expressions. It has almost the same organization as an ABL but, like a BDD, uses an index to represent variables. For simple signals (simple outputs - BEOUT, simple iternal signals - BEAUX, simple internal delayed signals - BEDLY), one GEX is created which corresponds to the expression that drives the signal. The GEX is stored into a specific field in the corresponding structure (NODE). For signals that have multiple expressions (registers, internal busses, bussed ports), one GEX is created for each expression and stored in the corresponding field of the structure (CNDNODE for conditions or VALNODE for the value).

*fig_pnt* represents the pointer of the description.

## Example

```
#include <beh109.h>
struct befig *befig_pnt;

beh_makgex (befig_pnt);
```

## See Also

**[beh](https://linux.die.net/man/3/beh)** (3), **befig** (3), **berin** (3), **beaux** (3), **bereg** (3), **[beh_debug](https://linux.die.net/man/3/beh_debug)** (3), **[beh_makbdd](https://linux.die.net/man/3/beh_makbdd)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMtNOe3O1ylcwjtcbhOD7vQ&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/transfer/327855ad/22f2e8ee-0e5d-47e7-a132-e4b55ea1c94f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/transfer/327855ad/22f2e8ee-0e5d-47e7-a132-e4b55ea1c94f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQ5X1nxsfyNbJOYKJJGNdqUohnhWob9MJ9QtK3xwOScFBEmSHVDjtq19dTFQrAN5Oii2bG_nhCmCqr9rBPrIvIzWZHw0g)