---
title: pfm_strerror(3) - Linux man page
source: "https://linux.die.net/man/3/pfm_strerror"
---

# pfm_strerror(3) - Linux man page

## Name

pfm_strerror - return string describing error code

## Synopsis

```
#include <perfmon/pfmlib.h>

char *pfm_strerror(int   code);
```

## Description

This function returns a string which describes the libpfm error value in **code** . The string returned by the call must be considered as read only.

The function must **only** be used on libpfm calls. It is not designed to handle OS system call errors.

## Return

The function returns a pointer to the string describing the error code. If code is invalid then the default error message is returned.

## Errors

If the error code is invalid, then the function returns a pointer to a string which says "unknown error code".

## Author

Stephane Eranian <[eranian@hpl.hp.com](mailto:eranian@hpl.hp.com)>

## Referenced By

**[libpfm](https://linux.die.net/man/3/libpfm)** (3)