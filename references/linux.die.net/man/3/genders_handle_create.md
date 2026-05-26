---
title: "genders_handle_create(3): create genders handle - Linux man page"
source: "https://linux.die.net/man/3/genders_handle_create"
---

# genders_handle_create(3) - Linux man page

## Name

genders_handle_create - create a genders handle

## Synopsis

**#include <genders.h>**

**genders_t genders_handle_create(void);**

## Description

**genders_handle_create()** creates a genders handle for use with the genders C API. A genders handle is of type genders_t, which is defined in genders.h. The genders handle must be passed to most of the genders C API functions.

## Return Values

On success, a genders handle (datatype genders_t) will be returned. On error, NULL is returned.

## Files

/usr/include/genders.h

## See Also

**[genders_handle_destroy](https://linux.die.net/man/3/genders_handle_destroy)** (3), **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3)

## Referenced By

**[genders_getattr](https://linux.die.net/man/3/genders_getattr)** (3), **[genders_getattr_all](https://linux.die.net/man/3/genders_getattr_all)** (3), **[genders_getnodename](https://linux.die.net/man/3/genders_getnodename)** (3), **[genders_getnodes](https://linux.die.net/man/3/genders_getnodes)** (3), **[genders_getnumnodes](https://linux.die.net/man/3/genders_getnumnodes)** (3), **[genders_index_attrvals](https://linux.die.net/man/3/genders_index_attrvals)** (3), **[genders_isnode](https://linux.die.net/man/3/genders_isnode)** (3), **[genders_nodelist_create](https://linux.die.net/man/3/genders_nodelist_create)** (3), **[genders_parse](https://linux.die.net/man/3/genders_parse)** (3), **[genders_query](https://linux.die.net/man/3/genders_query)** (3), **[genders_testattr](https://linux.die.net/man/3/genders_testattr)** (3), **[genders_testquery](https://linux.die.net/man/3/genders_testquery)** (3), **[libgenders](https://linux.die.net/man/3/libgenders)** (3)