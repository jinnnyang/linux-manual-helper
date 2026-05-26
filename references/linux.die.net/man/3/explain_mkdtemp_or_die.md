---
title: explain_mkdtemp_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_mkdtemp_or_die"
---

# explain_mkdtemp_or_die(3) - Linux man page

## Name

explain_mkdtemp_or_die - create a unique temporary directory and report errors

## Synopsis

#include <libexplain/mkdtemp.h>  
char *explain_mkdtemp_or_die(char *pathname);  
char *explain_mkdtemp_on_error(char *pathname);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/efcf5c35-4b37-4c96-82a6-8ee27b493a8e.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSsUtSg7bWbHk3oz3ONcLZkBiyjt5lXQtn-oz73cJHG9yP0kUAaKAQroWm04tc8XRWa80PShnI0Emnm-m6KxMKWSa-gJQ)

The **explain_mkdtemp_or_die** function is used to call the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mkdtemp](https://linux.die.net/man/3/explain_mkdtemp)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_mkdtemp_on_error** function is used to call the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mkdtemp](https://linux.die.net/man/3/explain_mkdtemp)** (3) function, but still returns to the caller.

*pathname*
: The pathname, exactly as to be passed to the **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

## Return Value

The **explain_mkdtemp_or_die** function only returns on success, see **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_mkdtemp_on_error** function always returns the value return by the wrapped **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) system call.

## Example

The **explain_mkdtemp_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  char *result = explain_mkdtemp_or_die(pathname);
  ```

## See Also

**[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3)

: create a unique temporary directory

**[explain_mkdtemp](https://linux.die.net/man/3/explain_mkdtemp)** (3)
: explain **[mkdtemp](https://linux.die.net/man/3/mkdtemp)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)