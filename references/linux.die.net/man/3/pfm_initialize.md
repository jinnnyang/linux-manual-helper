---
title: pfm_initialize(3) - Linux man page
source: "https://linux.die.net/man/3/pfm_initialize"
---

# pfm_initialize(3) - Linux man page

## Name

pfm_initialize - initialize performance monitoring library

## Synopsis

```
#include <perfmon/pfmlib.h>

int pfm_initialize(void);
```

## Description

This is the first function that a program using the library **must** call otherwise the library will not function at all. This function probes the host PMU and initialize the internal state of the library. In the case of a multi-threaded application, this function needs to be called only once, most likely by the initial thread.

## Return

The function returns whether or not it was successful, i.e., the host PMU has been correctly identified and is supported. A return value of **PFMLIB_SUCCESS** indicates success, otherwise the value is an error code.

## Errors

**PFMLIB_ERR_NOTSUPP**

: the host PMU is not supported.

## Author

Stephane Eranian <[eranian@hpl.hp.com](mailto:eranian@hpl.hp.com)>

## Referenced By

**[libpfm](https://linux.die.net/man/3/libpfm)** (3)