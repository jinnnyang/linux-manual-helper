---
title: explain_strtoull_or_die(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/explain_strtoull_or_die"
---

# explain_strtoull_or_die(3) - Linux man page

## Name

explain_strtoull_or_die - convert string to integer and report errors

## Synopsis

#include <libexplain/strtoull.h>  
unsigned long long explain_strtoull_or_die(const char *nptr, char **endptr, int base);  
unsigned long long explain_strtoull_on_error(const char *nptr, char **endptr, int base))

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFr78PgwVHQOz1k6nt42FPw&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)

The **explain_strtoull_or_die** function is used to call the **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtoull](https://linux.die.net/man/3/explain_strtoull)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_strtoull_on_error** function is used to call the **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_strtoull](https://linux.die.net/man/3/explain_strtoull)** (3) function, but still returns to the caller.

*nptr*

The nptr, exactly as to be passed to the **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call.

*endptr*

The endptr, exactly as to be passed to the **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call.

*base*

The base, exactly as to be passed to the **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call.

## Return Value

The **explain_strtoull_or_die** function only returns on success, see **[strtoull](https://linux.die.net/man/3/strtoull)** (3) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_strtoull_on_error** function always returns the value return by the wrapped **[strtoull](https://linux.die.net/man/3/strtoull)** (3) system call.

## Example

The **explain_strtoull_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  unsigned long long result = explain_strtoull_or_die(nptr, endptr, base);
  ```

## See Also

**[strtoull](https://linux.die.net/man/3/strtoull)** (3)

: convert a string to an unsigned long integer

**[explain_strtoull](https://linux.die.net/man/3/explain_strtoull)** (3)
: explain **[strtoull](https://linux.die.net/man/3/strtoull)** (3) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)