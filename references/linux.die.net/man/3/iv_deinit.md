---
title: "iv_deinit(3): initialise/deinitialise ivykis - Linux man pagetemu"
source: "https://linux.die.net/man/3/iv_deinit"
---

# iv_deinit(3) - Linux man page

## Name

iv_init, iv_deinit, iv_inited - initialise and deinitialise ivykis

## Synopsis

**#include <iv.h>**

**void iv_init(void);**  
**void iv_deinit(void);**  
**int iv_inited(void);**

## Description

**iv_init** initialises the current thread's ivykis event loop.

Each thread that wants to use ivykis must call **iv_init** before any other ivykis functions are called.

The very first call to **iv_init** in a process must run to completion before other threads are allowed to call **iv_init,** but subsequent calls to **iv_init** can be done concurrently.

**iv_deinit** frees all resources allocated by ivykis in this thread, and should be called before this thread exits.

**iv_inited** returns true if **iv_init** has been called in this thread. After **iv_deinit** is called, it will return false.

## See Also

***[ivykis](https://linux.die.net/man/3/ivykis)** (3)* , ***[iv_examples](https://linux.die.net/man/3/iv_examples)** (3)* '9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEJ0TMRCalSGDaG_Iz6c0dJY&pixel=true) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0cc10aed27cf41fe9b4f25c96e273a65-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/a02ec990541b0560a05116ec9c9727a7.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2f95978-38c7-4089-8751-717b225a56d1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2f95978-38c7-4089-8751-717b225a56d1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)