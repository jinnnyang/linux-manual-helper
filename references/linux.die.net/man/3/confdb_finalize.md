---
title: confdb_finalize(3) - Linux man page
source: "https://linux.die.net/man/3/confdb_finalize"
---

# confdb_finalize(3) - Linux man page

## Name

confdb_finalize - Terminate a connection to the CONFDB service

## Synopsis

**#include <corosync/confdb.h>**

**int confdb_finalize(confdb_handle_t** *handle* **);**

## Description

The **confdb_finalize** function is used to close a connection to the configuration dabatase API. Once the connection is finalized, the handle may not be used again by applications. No more callbacks will be dispatched from the **confdb_dispatch function.**

## Return Value

This call returns the CONFDB_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[confdb_overview](https://linux.die.net/man/8/confdb_overview)** (8), **[confdb_initialize](https://linux.die.net/man/3/confdb_initialize)** (3), **confdb_finalize** (3), **[confdb_dispatch](https://linux.die.net/man/3/confdb_dispatch)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **[confdb_object_destroy](https://linux.die.net/man/3/confdb_object_destroy)** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **[confdb_object_find_start](https://linux.die.net/man/3/confdb_object_find_start)** (3), **[confdb_object_find](https://linux.die.net/man/3/confdb_object_find)** (3), **[confdb_object_iter_start](https://linux.die.net/man/3/confdb_object_iter_start)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_key_iter_start](https://linux.die.net/man/3/confdb_key_iter_start)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3),

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3)