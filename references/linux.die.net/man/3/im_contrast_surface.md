---
title: "im_contrast_surface(3): make contrast surface - Linux man pagetemu"
source: "https://linux.die.net/man/3/im_contrast_surface"
---

# im_contrast_surface(3) - Linux man page

## Name

im_contrast_surface, im_contrast_surface_raw - Generate contrast surface

## Synopsis

```
#include <vips/vips.h>
int im_contrast_surface( IMAGE *in, IMAGE *out, int half_win_size, int
spacing );
int im_contrast_surface_raw( IMAGE *in, IMAGE *out, int half_win_size,
int spacing );
```

## Description

These functions generate an image where the value of each pixel represents the contrast within a square window of size 2 * half_win_size + 1 centred on the corresponsing point in the input image.

The output is sub-sampled by a factor of spacing.

Input must be single-band uncoded uchar, WIO or PIO.

Output is single-band uncoded uint, WIO or PIO.

In *****im_contrast_surface** (3)*** , pixels beyond the edges of the input image are considered to be have the value of the nearest pixel which is in the image.

Alternatively, in *****im_contrast_surface_raw** (3)*** , pixels within half_win_size of the edge are not calculated, and output is smaller accordingly.

## Return Value

The functions returns 0 on success and -1 on error.

## Copyright

Copyright 2006, The Nottingham Trent University.

## Author

Tom Vajzovic '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEEdFHnSsgQHJEjm7vEZeLsU&pixel=true) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c160090cb29c4497860f7509f76bee4f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1f07be6a316043b7abe6eccf058e57c8-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSsyy74D7aKltJv6jZogAZmGigZgN-91SNBU-1hslJYyGtua_67Z_yAgXwCj9w0tQ8lNld9CC4IgnXn7hO1DwW7zL0qRQ)