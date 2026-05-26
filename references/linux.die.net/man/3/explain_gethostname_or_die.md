---
title: explain_gethostname_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_gethostname_or_die"
---

# explain_gethostname_or_die(3) - Linux man page

## Name

explain_gethostname_or_die - get/set hostname and report errors

## Synopsis

#include <libexplain/gethostname.h>  
void explain_gethostname_or_die(char *data, size_t data_size);  
intexplain_gethostname_on_error(char *data, size_t data_size);

## Description

The **explain_gethostname_or_die** function is used to call the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_gethostname](https://linux.die.net/man/3/explain_gethostname)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_gethostname_on_error** function is used to call the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_gethostname](https://linux.die.net/man/3/explain_gethostname)** (3) function, but still returns to the caller.

*data*

The data, exactly as to be passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

## Return Value

The **explain_gethostname_or_die** function only returns on success, see **[gethostname](https://linux.die.net/man/2/gethostname)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_gethostname_on_error** function always returns the value return by the wrapped **[gethostname](https://linux.die.net/man/2/gethostname)** (2) system call.

## Example

The **explain_gethostname_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_gethostname_or_die(data, data_size);
  ```

## See Also

**[gethostname](https://linux.die.net/man/2/gethostname)** (2)

: get/set hostname

**[explain_gethostname](https://linux.die.net/man/3/explain_gethostname)** (3)
: explain **[gethostname](https://linux.die.net/man/2/gethostname)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENUnulPQNuEieEQMNnj9ejY&pixel=true) ![https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/eee281798acc4c1fb6d70ffaadee2ecc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/e4ddd49a8ba64f0cbe7648bc8fe04bfc-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaS-64kaiNLZqkx1Li1JRsDbYFtuCGjgSnZdsJEs80uZqp0ZQwr7YdiIxSXsUAgKO0F5IY-x_w3cUPTIT6gKyL2BnrFp9A)