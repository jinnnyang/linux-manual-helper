---
title: confdb_object_destroy(3) - Linux man page
source: "https://linux.die.net/man/3/confdb_object_destroy"
---

# confdb_object_destroy(3) - Linux man page

## Name

confdb_object_destroy - Remove an object from the Configuration Database

## Synopsis

**#include <corosync/confdb.h>**

**confdb_error_t confdb_destroy(confdb_handle_t** *handle* **, unsigned int** *object_handle* **);**

## Description

The **confdb_object_destroy** call removes an object from the configuration database. It also remove all subkeys and all subobjects in the database, so be VERY CAREFUL!. The input value **object_handle** is the handle of the object to remove, this can be got from the **confdb_object_find** or **confdb_object_iter** calls or **confdb_object_create** calls.

## Return Value

This call returns the CONFDB_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[confdb_overview](https://linux.die.net/man/8/confdb_overview)** (8), **[confdb_initialize](https://linux.die.net/man/3/confdb_initialize)** (3), **[confdb_finalize](https://linux.die.net/man/3/confdb_finalize)** (3), **[confdb_dispatch](https://linux.die.net/man/3/confdb_dispatch)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **confdb_object_destroy** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **[confdb_object_find_start](https://linux.die.net/man/3/confdb_object_find_start)** (3), **[confdb_object_find](https://linux.die.net/man/3/confdb_object_find)** (3), **[confdb_object_iter_start](https://linux.die.net/man/3/confdb_object_iter_start)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_key_iter_start](https://linux.die.net/man/3/confdb_key_iter_start)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3),

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3)