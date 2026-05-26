---
title: stralloc_readyplus(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/stralloc_readyplus"
---

# stralloc_readyplus(3) - Linux man page

## Name

stralloc_readyplus - provide space in a stralloc

## Syntax

**#include <stralloc.h>**

int **stralloc_readyplus** (stralloc* *sa* ,size_t *len* );

## Description

stralloc_readyplus makes sure that *sa* has enough space allocated to hold an additional *len* bytes: If *sa* is not allocated, stralloc_ready allocates at least *len* bytes of space, and returns 1. If *sa* is already allocated, but not enough to hold *len* additional bytes, stralloc_ready allocates at least *sa* ->len+ *len* bytes of space, copies the old string into the new space, frees the old space, and returns 1. Note that this changes *sa* .s.

If stralloc_readyplus runs out of memory, it leaves *sa* alone and returns 0.

## Return Value

1 for success, 0 on memory allocation failure.

## See Also

***[stralloc_ready](https://linux.die.net/man/3/stralloc_ready)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEGelFW6JasYKKU4zOm40vB4&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)