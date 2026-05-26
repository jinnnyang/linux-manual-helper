---
title: "genders_errnum(3): genders error routines - Linux man page"
source: "https://linux.die.net/man/3/genders_errnum"
---

# genders_errnum(3) - Linux man page

## Name

genders_errnum, genders_strerror, genders_errormsg, genders_perror - genders error routines

## Synopsis

**#include <genders.h>**

**int genders_errnum(genders_t handle);**

**char *genders_strerror(int errnum);**

**char *genders_errormsg(genders_t handle);**

**void genders_perror(genders_t handle, const char *msg);**

## Description

**genders_errnum()** returns the error code stored in *handle* .

**genders_strerror()** returns a pointer to a string describing the error code *errnum* .

Generally, an error code is retrieved by **genders_errnum()** and then passed to **genders_strerror()** .

**genders_errormsg()** returns a pointer to a string describing the error stored in *handle* . It is logically equivalent to:

char *genders_strerror(genders_errnum(genders_t handle));

**genders_perror()** is similar to **[perror](https://linux.die.net/man/3/perror)** (3). It produces a message on standard error output, describing the error stored in *handle* . If *msg* is not NULL, the string pointed to by *msg* , a colon, and a blank are printed before the error message.

## Files

/usr/include/genders.h

## Referenced By

**[genders_getattr](https://linux.die.net/man/3/genders_getattr)** (3), **[genders_getattr_all](https://linux.die.net/man/3/genders_getattr_all)** (3), **[genders_getnodename](https://linux.die.net/man/3/genders_getnodename)** (3), **[genders_getnodes](https://linux.die.net/man/3/genders_getnodes)** (3), **[genders_getnumnodes](https://linux.die.net/man/3/genders_getnumnodes)** (3), **[genders_handle_destroy](https://linux.die.net/man/3/genders_handle_destroy)** (3), **[genders_index_attrvals](https://linux.die.net/man/3/genders_index_attrvals)** (3), **[genders_isnode](https://linux.die.net/man/3/genders_isnode)** (3), **[genders_load_data](https://linux.die.net/man/3/genders_load_data)** (3), **[genders_nodelist_create](https://linux.die.net/man/3/genders_nodelist_create)** (3), **[genders_parse](https://linux.die.net/man/3/genders_parse)** (3), **[genders_query](https://linux.die.net/man/3/genders_query)** (3), **[genders_testattr](https://linux.die.net/man/3/genders_testattr)** (3), **[genders_testquery](https://linux.die.net/man/3/genders_testquery)** (3), **[libgenders](https://linux.die.net/man/3/libgenders)** (3)