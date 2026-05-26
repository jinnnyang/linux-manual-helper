---
title: confdb_dispatch(3) - Linux man page
source: "https://linux.die.net/man/3/confdb_dispatch"
---

# confdb_dispatch(3) - Linux man page

## Name

confdb_dispatch - Dispatches callbacks from the CONFDB service

## Synopsis

**#include <corosync/confdb.h>**

**int confdb_dispatch(confdb_handle_t** *handle* **, confdb_dispatch_t *** *dispatch_types* **);**

## Description

The **confdb_dispatch** function is used to dispatch configuration changes.

Each application may have several connections to the CONFDB API. Each application uses the *handle* argument to uniquely identify the connection.

The *dispatch_types* argument is used to identify the type of dispatch to execute. The possible types are defined by the structure:

: 
  ```
  typedef enum {
          CONFDB_DISPATCH_ONE,
          CONFDB_DISPATCH_ALL,
          CONFDB_DISPATCH_BLOCKING
  } confdb_dispatch_t;
  ```

The dispatch values have the following meanings:
**CONFDB_DISPATCH_ONE**
: Dispatch at least one callback, blocking until the callback is dispatched.

**CONFDB_DISPATCH_ALL**
: Dispatch all waiting callbacks without blocking to wait for any callbacks.

**CONFDB_DISPATCH_BLOCKING**
: Dispatch all callbacks blocking indefinitely. This is used in a threaded program where a thread is created, and then confdb_dispatch() is called immediately from the created thread to execute callbacks.

## Return Value

This call returns the CONFDB_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[confdb_overview](https://linux.die.net/man/8/confdb_overview)** (8), **[confdb_initialize](https://linux.die.net/man/3/confdb_initialize)** (3), **[confdb_finalize](https://linux.die.net/man/3/confdb_finalize)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **[confdb_object_destroy](https://linux.die.net/man/3/confdb_object_destroy)** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **[confdb_object_find_start](https://linux.die.net/man/3/confdb_object_find_start)** (3), **[confdb_object_find](https://linux.die.net/man/3/confdb_object_find)** (3), **[confdb_object_iter_start](https://linux.die.net/man/3/confdb_object_iter_start)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_key_iter_start](https://linux.die.net/man/3/confdb_key_iter_start)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3),

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3)