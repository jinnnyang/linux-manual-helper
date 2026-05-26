---
title: pfm_get_version(3) - Linux man page
source: "https://linux.die.net/man/3/pfm_get_version"
---

# pfm_get_version(3) - Linux man page

## Name

pfm_get_version - get performance monitoring library version

## Synopsis

```
#include <perfmon/pfmlib.h>

int pfm_get_version(unsigned int *  version);
```

## Description

This function can be called at any time to get the revision level of the library. The version is encoded into an unsigned integer and returned in the **version** argument. A revision number is composed of two fields: a major number and a minor number. Both can be extracted from the returned argument using macros provided in the header file:

****PFMLIB_MAJ_VERSION** (v)**
: returns the major number encoded in v.

****PFMLIB_MIN_VERSION** (v)**
: returns the minor number encoded in v.

## Return

The function returns whether or not it was successful. A return value of **PFMLIB_SUCCESS** indicates success, otherwise the value is the error code.

## Errors

**PFMLIB_ERR_INVAL**

: the argument is invalid, most likely a NULL pointer.

## Author

Stephane Eranian <[eranian@hpl.hp.com](mailto:eranian@hpl.hp.com)>

## Referenced By

**[libpfm](https://linux.die.net/man/3/libpfm)** (3)