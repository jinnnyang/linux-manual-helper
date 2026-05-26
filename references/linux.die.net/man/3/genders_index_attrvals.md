---
title: genders_index_attrvals(3) - Linux man page
source: "https://linux.die.net/man/3/genders_index_attrvals"
---

# genders_index_attrvals(3) - Linux man page

## Name

genders_index_attrvals - internally index attribute values in genders

## Synopsis

**#include <genders.h>**

**int genders_index_attrvals(genders_t handle, const char *attr);**

## Description

**genders_index_attrvals()** internally indexes attribute values in a genders handle so that genders searches can be done more quickly in the **[genders_getnodes](https://linux.die.net/man/3/genders_getnodes)** (3) and **genders_isattrval** (3) functions.

Only one attribute can be indexed at a time through this function. Subsequent calls to this function with a different attribute will overwrite earlier indexes.

## Return Values

On success, 0 is returned. On error, -1 is returned, and an error code is returned in *handle* . The error code can be retrieved via **[genders_errnum](https://linux.die.net/man/3/genders_errnum)** (3) , and a description of the error code can be retrieved via **genders_strerror** (3). Error codes are defined in genders.h.

## Errors

**GENDERS_ERR_NULLHANDLE**

: The *handle* parameter is NULL. The genders handle must be created with **[genders_handle_create](https://linux.die.net/man/3/genders_handle_create)** (3).

**GENDERS_ERR_NOTLOADED**
: **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3) has not been called to load genders data.

**GENDERS_ERR_PARAMETERS**
: An incorrect parameter has been passed in.

**GENDERS_ERR_NOTFOUND**
: The attribute pointed to by *attr* cannot be found in the genders file.

**GENDERS_ERR_OUTMEM**
: **[malloc](https://linux.die.net/man/3/malloc)** (3) has failed internally, system is out of memory.

**GENDERS_ERR_MAGIC**
: *handle* has an incorrect magic number. *handle* does not point to a genders handle or *handle* has been destroyed by **[genders_handle_destroy](https://linux.die.net/man/3/genders_handle_destroy)** (3).

**GENDERS_ERR_INTERNAL**
: An internal system error has occurred.

## Files

/usr/include/genders.h

## See Also

**[libgenders](https://linux.die.net/man/3/libgenders)** (3), **[genders_handle_create](https://linux.die.net/man/3/genders_handle_create)** (3), **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3), **[genders_getnodes](https://linux.die.net/man/3/genders_getnodes)** (3), **genders_isattrval** (3), **[genders_errnum](https://linux.die.net/man/3/genders_errnum)** (3), **genders_strerror** (3)