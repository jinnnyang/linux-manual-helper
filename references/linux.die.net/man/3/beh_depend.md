---
title: beh_depend(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/beh_depend"
---

# beh_depend(3) - Linux man page

## Name

**beh_depend** - compute forward dependencies in a description

## Synopsys

```
void beh_depend (fig_pnt)
struct befig *fig_pnt;
```

## Parameters

*fig_pnt*

pointer of the BEFIG structure

## Description

**beh_depend()** analyzes the forward dependencies in a whole description (a BEFIG). Forward dependency means, for each input finding out the set of outputs that depend on it.

*fig_pnt* represents the pointer of the description to be analyzed.

After the analysis is acheived, **beh_depend** produces a set of dependency lists for each input. Each dependency list is a list of pointers to those outputs that depends on the input. A seprate list is produced for each type of outputs (BEOUT, BEREG, BEAUX, BEBUX, BEMSG, BEDLY, BEBUS).

## Example

```
#include <beh109.h>
struct befig *befig_pnt;

beh_depend (befig_pnt);
```

## See Also

**[beh](https://linux.die.net/man/3/beh)** (3), **befig** (3), **berin** (3), **beaux** (3), **bereg** (3), **[beh_debug](https://linux.die.net/man/3/beh_debug)** (3)

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMtNOe3O1ylcwjtcbhOD7vQ&pixel=true) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQnwvI1ykA9XGZLNk4WdZLJxXEoiqTQuXFTlC8zZoRGW2GQZ7NV4hHco4YcP-HmUd85rxxS9Vp4Jdm87HrtfiumKg_Zuw)