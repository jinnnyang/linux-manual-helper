---
title: explain_mknod_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_mknod_or_die"
---

# explain_mknod_or_die(3) - Linux man page

## Name

explain_mknod_or_die - create a special or ordinary file and report errors

## Synopsis

#include <libexplain/mknod.h>  
void explain_mknod_or_die(const char *pathname, mode_t mode, dev_t dev);  
int explain_mknod_on_error(const char *pathname, mode_t mode, dev_t dev);

## Description

The **explain_mknod_or_die** function is used to call the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mknod](https://linux.die.net/man/3/explain_mknod)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_mknod_on_error** function is used to call the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mknod](https://linux.die.net/man/3/explain_mknod)** (3) function, but still returns to the caller.

*pathname*
: The pathname, exactly as to be passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*mode*

The mode, exactly as to be passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

*dev*

The dev, exactly as to be passed to the **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

## Return Value

The **explain_mknod_or_die** function only returns on success, see **[mknod](https://linux.die.net/man/2/mknod)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_mknod_on_error** function always returns the value return by the wrapped **[mknod](https://linux.die.net/man/2/mknod)** (2) system call.

## Example

The **explain_mknod_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_mknod_or_die(pathname, mode, dev);
  ```

## See Also

**[mknod](https://linux.die.net/man/2/mknod)** (2)

: create a special or ordinary file

**[explain_mknod](https://linux.die.net/man/3/explain_mknod)** (3)
: explain **[mknod](https://linux.die.net/man/2/mknod)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/74f9a13e/ad5fcac9-28da-4673-8e52-8cb9ac499de9/3a9e167a67a3bd61ddeec03ff4fdf63a.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/682243a23226439882cae59598c5d049-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQbtXPitE7AHpr4XOZrEC5hGf2qo7h-9V67nshAJiJJTgFXCdpBNnoZiFT0c0KNstZ_GRS3DwUBEk2O1sO8pjHfInO0pQ)