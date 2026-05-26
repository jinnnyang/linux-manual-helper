---
title: range_strinbuf(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/range_strinbuf"
---

# range_strinbuf(3) - Linux man page

## Name

range_strinbuf - range check for string in buffer

## Syntax

**#include <rangecheck.h>**

int **range_strinbuf** (const void* buf,size_t len,const void* stringstart);

## Description

range_strinbuf checks that the ASCIIZ-string starting at *stringstart* starts and ends within the buffer *buf* [0.. *len* -1].

If the string is not 0-terminated but the length is known beforehand, use range_arrayinbuf instead.

## Return Value

If the buffer is implausible (buf is NULL or buf+len has an integer overflow), return 0.

If *stringstart* points before or after the buffer, return 0.

If there is no '\0' within the buffer, return 0.

Otherwise, return 1.

## See Also

***[rangecheck](https://linux.die.net/man/3/rangecheck)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJN7WbDWK3W58S5rMkLcywc&pixel=true) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/1c1f28b3fc1948d29104e450a3655044-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/1c1f28b3fc1948d29104e450a3655044-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)