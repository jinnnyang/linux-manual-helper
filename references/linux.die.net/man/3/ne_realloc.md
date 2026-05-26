---
title: "ne_realloc(3): memory allocation wrappers - Linux man pagetemu"
source: "https://linux.die.net/man/3/ne_realloc"
---

# ne_realloc(3) - Linux man page

## Name

ne_malloc, ne_calloc, ne_realloc, ne_strdup, ne_strndup, ne_oom_callback - memory allocation wrappers

## Synopsis

```
#include <ne_alloc.h>
```

**void *ne_malloc(size_t** *size* **);**
**void *ne_calloc(size_t** *size* **);**
**void *ne_realloc(void *** *size* **, size_t** *len* **);**
**char *ne_strdup(const char *** *s* **);**
**char *ne_strndup(const char *** *s* **, size_t** *size* **);**
**void ne_oom_callback(void (*** *callback* **)(void));**

## Description

The functions **ne_malloc** , **ne_calloc** , **ne_realloc** , **ne_strdup** and **ne_strdnup** provide wrappers for the equivalent functions in the standard C library. The wrappers provide the extra guarantee that if the C library equivalent returns NULL when no memory is available, an optional callback will be called, and the library will then call **abort** ().

**ne_oom_callback** registers a callback which will be invoked if an out of memory error is detected.

## Notes

If the operating system uses optimistic memory allocation, the C library memory allocation routines will not return NULL, so it is not possible to gracefully handle memory allocation failures.

## Author

**Joe Orton** <[neon@lists.manyfish.co.uk](mailto:neon@lists.manyfish.co.uk)>

: Author.

## Copyright

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEPglex7NZmL3PFILw85h9ec&pixel=true) ![https://img.kwcdn.com/product/fancy/ac7daf3d-bb33-48e1-9224-58ccfe2ea22a.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/ac7daf3d-bb33-48e1-9224-58ccfe2ea22a.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSwh0k6sbqeawlztJwDbKE7BqDTJ2DB6FpS2-ZcjbZlYDJjc_nOTPyhvJJsNsTR5ROSOMguzEBT_1o9fnmOLBd18ysh0Q)