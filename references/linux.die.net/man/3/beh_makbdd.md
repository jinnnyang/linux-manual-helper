---
title: beh_makbdd(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/beh_makbdd"
---

# beh_makbdd(3) - Linux man page

## Name

**beh_makbdd** - create a BDD for each expression in a description

## Synopsys

```
void beh_makbdd (fig_pnt)
struct befig *fig_pnt;
```

## Parameters

*fig_pnt*

pointer of the BEFIG structure

## Description

**beh_makbdd()** reads a whole behavioral description (a BEFIG) and creates a BDD for each expression present in the description. For simple signals (simple outputs - BEOUT, simple iternal signals - BEAUX, simple internal delayed signals - BEDLY), one BDD is created which corresponds to the expression that drives the signal. The BDD is stored into a specific field in the corresponding structure (NODE). For signals that have multiple expressions (registers, internal busses, bussed ports), one BDD is created for each expression and stored in the corresponding field of the structure (CNDNODE for conditions or VALNODE for the value).

*fig_pnt* represents the pointer of the description.

## Example

```
#include <beh109.h>
struct befig *befig_pnt;

beh_makbdd (befig_pnt);
```

## See Also

**[beh](https://linux.die.net/man/3/beh)** (3), **befig** (3), **berin** (3), **beaux** (3), **bereg** (3), **[beh_debug](https://linux.die.net/man/3/beh_debug)** (3)

## Referenced By

**[beh_makgex](https://linux.die.net/man/3/beh_makgex)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMtNOe3O1ylcwjtcbhOD7vQ&pixel=true) ![https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/6861dde8-c473-4a54-a17a-592e4f9f9318.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRZoa2IRHAXZAqfjcMnQKFGRBxTc2_BcZGieDlmVi0CId-JqdUmoduLA3cxaVg9ymzKC7_GyqhTGVRNR0QJ92RIIFnJRw)