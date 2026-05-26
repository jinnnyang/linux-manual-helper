---
title: "freeptype(3): free ptype_list - Linux man pagetemu"
source: "https://linux.die.net/man/3/freeptype"
---

# freeptype(3) - Linux man page

## Name

freeptype - free a **ptype_list**

## Synopsys

```
#include "mut.h"
ptype_list ∗freeptype(pt)
ptype_list ∗pt;
```

## Parameter

*pt*

Pointer to the ptype list to be freed

## Description

**freeptype** frees the **ptype_list** pointed to by *pt* . All the elements of the list are put back in the list of free blocks.

## Example

```
#include "mut.h"
void free_from(c, i) /∗ erase list from ith element ∗/
ptype_list ∗c;
int i;
{
ptype_list ∗t;
```

**while (i--)**

**c = c->NEXT;**

**t = c->NEXT, c->NEXT = NULL;**

****freeptype** (t);**

**}**

## See Also

**mbk** (1), **[ptype](https://linux.die.net/man/3/ptype)** (3), **[addptype](https://linux.die.net/man/3/addptype)** (3), **[getptype](https://linux.die.net/man/3/getptype)** (3), **[delptype](https://linux.die.net/man/3/delptype)** (3).

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEO6-YamdyI7gAh5KyPA4zpw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/2024-09-03/1725348962877-3088dcfb607b475d8545c52166d6e058-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSbeY4Ak0KZoat1GOpfgaVKBpDkWJRKwIix8uUj4ShybT9CKE1n4H1dg-7r8O0eAR7ujfqyUyZJ37JUQFgOhCDsnNNlKw)