---
title: confdb_initialize(3) - Linux man page
source: "https://linux.die.net/man/3/confdb_initialize"
---

# confdb_initialize(3) - Linux man page

## Name

confdb_initialize - Create a new connection to the ConfDb service

## Synopsis

**#include <corosync/confdb.h>**

**int confdb_initialize(confdb_handle_t *** *handle* **, confdb_callbacks_t *** *callbacks* **);**

## Description

The **confdb_initialize** function is used to initialize a connection to the configuration database API.

Each application may have several connections to the CONFDB API. Each application uses the *handle* argument to uniquely identify the connection. The *handle* argument is then used in other function calls to identify the connection to be used for communication with the CONFDB service.

Every time the configuration database is updated, the callback is called. The callback function is described by the following type definitions:

: 
  ```
  typedef void (*confdb_change_notify_fn_t) (
  ```
: 
  confdb_handle_t handle,
  
  unsigned int parent_object_handle,
  
  unsigned int object_handle,
  
  void *object_name,
  
  int object_name_len,
  
  void *key_name,
  
  int key_name_len,
  
  void *key_value,
  
  int key_value_len);

The *callbacks* argument is of the type:
: 
  ```
  typedef struct {
  confdb_change_notify_fn_t confdb_change_notify_fn;
  } confdb_callbacks_t;
  ```

When a configuration change occurs, the callback is called from the **confdb_dispatch()** function.

## Return Value

This call returns the CONFDB_OK value if successful, otherwise an error is returned.

## Bugs

Callbacks are not support at the moment.

## Errors

The errors are undocumented.

## See Also

**[confdb_overview](https://linux.die.net/man/8/confdb_overview)** (8), **[confdb_finalize](https://linux.die.net/man/3/confdb_finalize)** (3), **[confdb_fd_get](https://linux.die.net/man/3/confdb_fd_get)** (3), **[confdb_dispatch](https://linux.die.net/man/3/confdb_dispatch)** (3),

## Referenced By

**[confdb_context_get](https://linux.die.net/man/3/confdb_context_get)** (3), **[confdb_context_set](https://linux.die.net/man/3/confdb_context_set)** (3), **[confdb_key_create](https://linux.die.net/man/3/confdb_key_create)** (3), **[confdb_key_delete](https://linux.die.net/man/3/confdb_key_delete)** (3), **[confdb_key_get](https://linux.die.net/man/3/confdb_key_get)** (3), **[confdb_key_iter](https://linux.die.net/man/3/confdb_key_iter)** (3), **[confdb_key_replace](https://linux.die.net/man/3/confdb_key_replace)** (3), **[confdb_object_create](https://linux.die.net/man/3/confdb_object_create)** (3), **[confdb_object_destroy](https://linux.die.net/man/3/confdb_object_destroy)** (3), **[confdb_object_find](https://linux.die.net/man/3/confdb_object_find)** (3), **[confdb_object_iter](https://linux.die.net/man/3/confdb_object_iter)** (3), **[confdb_object_parent_get](https://linux.die.net/man/3/confdb_object_parent_get)** (3), **[corosync-objctl](https://linux.die.net/man/8/corosync-objctl)** (8)