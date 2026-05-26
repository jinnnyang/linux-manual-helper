---
title: explain_tempnam_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_tempnam_or_die"
---

# explain_tempnam_or_die(3) - Linux man page

## Name

explain_tempnam_or_die - create a name for a temporary file and report errors

## Synopsis

#include <libexplain/tempnam.h>  
char *explain_tempnam_or_die(const char *dir, const char *prefix);  
char *explain_tempnam_on_error(const char *dir, const char *prefix);

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAvdxEEtRPmxk8OLdVOXt1o&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQlWvLda7S2fB2UuU_70nLPUDLaGiYpBId6cY4BNLiu1XmVuNjzLosCfKA3CiY1qBJaAZWaFsFFa5M1M_en_Fxi-SCo2A)

The **explain_tempnam_or_die** function is used to call the **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tempnam](https://linux.die.net/man/3/explain_tempnam)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_tempnam_on_error** function is used to call the **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_tempnam](https://linux.die.net/man/3/explain_tempnam)** (3) function, but still returns to the caller.

*dir*

The dir, exactly as to be passed to the **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call.

*prefix*

The prefix, exactly as to be passed to the **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call.

## Return Value

The **explain_tempnam_or_die** function only returns on success, see **[tempnam](https://linux.die.net/man/3/tempnam)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_tempnam_on_error** function always returns the value return by the wrapped **[tempnam](https://linux.die.net/man/3/tempnam)** (3) system call.

## Example

The **explain_tempnam_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  char *result = explain_tempnam_or_die(dir, prefix);
  ```

## See Also

**[tempnam](https://linux.die.net/man/3/tempnam)** (3)

: create a name for a temporary file

**[explain_tempnam](https://linux.die.net/man/3/explain_tempnam)** (3)
: explain **[tempnam](https://linux.die.net/man/3/tempnam)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)