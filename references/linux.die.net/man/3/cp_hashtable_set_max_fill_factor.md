---
title: cp_hashtable_set_max_fill_factor(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/cp_hashtable_set_max_fill_factor"
---

# cp_hashtable_set_max_fill_factor(3) - Linux man page

## Name

cp_hashtable_set_min_fill_factor, cp_hashtable_set_max_fill_factor - set minimal/maximal fill factors for table resizing

## Synopsis

#include <cprops/hashtable.h>

**int cp_hashtable_set_min_fill_factor(cp_hashtable *** *table* **, int** *factor* **);**  
**int cp_hashtable_set_max_fill_factor(cp_hashtable *** *table* **, int** *factor* **);**

## Description

*factor* is the fill factor in percent beyond which a table resize will be triggered upon entry removal ( **cp_hashtable_set_min_fill_factor** ) or insertion ( **cp_hashtable_set_max_fill_factor** ). The default values are 5 and 70 respectively.

Resizing may be disabled completely by setting the **COLLECTION_MODE_NORESIZE** bit on a table's mode.

## Return Value

**cp_hashtable_set_max_fill_factor** and **cp_hashtable_set_min_fill_factor** return 0 on success or -1 if a locking error occurs.

## See Also

***[cp_hashtable_set_min_size](https://linux.die.net/man/3/cp_hashtable_set_min_size)** (3)* , ***[cp_hashtable_set_mode](https://linux.die.net/man/3/cp_hashtable_set_mode)** (3)*

## Referenced By

**[cp_hashtable_create](https://linux.die.net/man/3/cp_hashtable_create)** (3), **[cp_hashtable_put](https://linux.die.net/man/3/cp_hashtable_put)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKzkZPQA1SojFuFzmf2WisU&pixel=true) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRRNAtfLRgPMS5qRkKS7TXadh9W4MIosVnn6RYDoBtRaYOOpH_iUfv5TKtDvxOKYTEDt84azS-ew62nbmb7s0iCnZpn2Q)