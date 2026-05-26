---
title: explain_mkostemp_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_mkostemp_or_die"
---

# explain_mkostemp_or_die(3) - Linux man page

## Name

explain_mkostemp_or_die - create a unique temporary file and report errors

## Synopsis

#include <libexplain/mkostemp.h>  
int explain_mkostemp_or_die(char *templat, int flags);  
int explain_mkostemp_on_error(char *templat, int flags);

## Description

The **explain_mkostemp_or_die** function is used to call the **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mkostemp](https://linux.die.net/man/3/explain_mkostemp)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_mkostemp_on_error** function is used to call the **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_mkostemp](https://linux.die.net/man/3/explain_mkostemp)** (3) function, but still returns to the caller.

*templat*

The template, exactly as to be passed to the **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call.

*flags*

The flags, exactly as to be passed to the **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call.

## Return Value

The **explain_mkostemp_or_die** function only returns on success, see **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_mkostemp_on_error** function always returns the value return by the wrapped **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) system call.

## Example

The **explain_mkostemp_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_mkostemp_or_die(templat, flags);
  ```

## See Also

**[mkostemp](https://linux.die.net/man/3/mkostemp)** (3)

: create a unique temporary file

**[explain_mkostemp](https://linux.die.net/man/3/explain_mkostemp)** (3)
: explain **[mkostemp](https://linux.die.net/man/3/mkostemp)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3) '9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEBm2MNUw73l-nkDDEoGXQzk&pixel=true) ![https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f53d5567-0223-4e99-a421-69b15946d242.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/f2215851-fa6e-469a-afe2-80f4d8f186b9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/e2c54e7a-01fe-47cf-aecc-d29062d803f1.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTIVNn0mdP5aHkqsO53c6IgMQ1wnCFbqyp2P_IirmTCDbbUwGSqoSVOllUNimLWgkoF-2GUcZkd7SjmoumxQDTwBwgItQ)