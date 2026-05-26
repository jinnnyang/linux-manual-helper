---
title: genders_handle_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/genders_handle_destroy"
---

# genders_handle_destroy(3) - Linux man page

## Name

genders_handle_destroy - destroys a genders handle

## Synopsis

**#include <genders.h>**

**int genders_handle_destroy(genders_t handle);**

## Description

**genders_handle_destroy()** destroys the genders handle pointed to by *handle* and frees all allocated memory associated with it.

## Return Values

On success, 0 is returned. On error, -1 is returned, and an error code is returned in *handle* . The error code can be retrieved via **[genders_errnum](https://linux.die.net/man/3/genders_errnum)** (3) , and a description of the error code can be retrieved via **genders_strerror** (3). Error codes are defined in genders.h.

## Errors

**GENDERS_ERR_NULLHANDLE**

: The *handle* parameter is NULL. The genders handle must be created with **[genders_handle_create](https://linux.die.net/man/3/genders_handle_create)** (3).

**GENDERS_ERR_MAGIC**
: *handle* has an incorrect magic number. *handle* does not point to a genders handle or *handle* has already been destroyed.

## Files

/usr/include/genders.h

## See Also

**[libgenders](https://linux.die.net/man/3/libgenders)** (3), **[genders_handle_create](https://linux.die.net/man/3/genders_handle_create)** (3), **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3), **[genders_errnum](https://linux.die.net/man/3/genders_errnum)** (3), **genders_strerror** (3)

## Referenced By

**[genders_getattr](https://linux.die.net/man/3/genders_getattr)** (3), **[genders_getattr_all](https://linux.die.net/man/3/genders_getattr_all)** (3), **[genders_getnodename](https://linux.die.net/man/3/genders_getnodename)** (3), **[genders_getnodes](https://linux.die.net/man/3/genders_getnodes)** (3), **[genders_getnumnodes](https://linux.die.net/man/3/genders_getnumnodes)** (3), **[genders_index_attrvals](https://linux.die.net/man/3/genders_index_attrvals)** (3), **[genders_isnode](https://linux.die.net/man/3/genders_isnode)** (3), **[genders_nodelist_create](https://linux.die.net/man/3/genders_nodelist_create)** (3), **[genders_parse](https://linux.die.net/man/3/genders_parse)** (3), **[genders_query](https://linux.die.net/man/3/genders_query)** (3), **[genders_testattr](https://linux.die.net/man/3/genders_testattr)** (3), **[genders_testquery](https://linux.die.net/man/3/genders_testquery)** (3)