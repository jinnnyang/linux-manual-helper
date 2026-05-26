---
title: viewloinscon(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/viewloinscon"
---

# viewloinscon(3) - Linux man page

## Name

**viewloinscon** - display elements of a **locon_list** attached to an instance

## Synopsys

```
#include "mlo.h"
void viewloinscon(ptcon)
locon_list ∗ptcon;
```

## Parameter

*ptcon*

Pointer to the **locon** to be scaned

## Description

**viewloinscon** scans all the primary elements of the **locon_list** loaded in ram, and displays a textual output of the data strcuture contents.  
Its use is mostly for debugging purposes, and educational ones, since the output is quite verbose, even if very easy to understand.

## Example

```
#include <stdio.h>
#include "mlo.h"
void view_inscon(ptins)
loins_list ∗ptins;
{
locon_list ∗inscon;
```

**for (inscon = ptins->LOCON; inscon; inscon = inscon->NEXT)**

**viewloinscon(inscon);**

**}**

## See Also

**mbk** (1), **[locon](https://linux.die.net/man/3/locon)** (3), **[loins](https://linux.die.net/man/3/loins)** (3), **[viewlo](https://linux.die.net/man/3/viewlo)** (3), **[viewlofig](https://linux.die.net/man/3/viewlofig)** (3), **[viewlotrs](https://linux.die.net/man/3/viewlotrs)** (3), **[viewlosig](https://linux.die.net/man/3/viewlosig)** (3), **viewloinscon** (3), **viewlofigcon** (3).

## Referenced By

**[viewlocap](https://linux.die.net/man/3/viewlocap)** (3), **[viewloins](https://linux.die.net/man/3/viewloins)** (3), **[viewlores](https://linux.die.net/man/3/viewlores)** (3), **[viewloself](https://linux.die.net/man/3/viewloself)** (3) '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEP01ofv9fnBLHY4u5dwVuSs&pixel=true) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d8b097fd-c24e-49ab-aad4-63a6ed71bee8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRBeQsrF6Oq15vwlXnYW_Nf0sGocJLLfAeD_Eo6kv60jaxEoS_1Q2cA6Mh6auZYXQbMsHyMLfONDBV5UVR_Y3X3PLwpBw)