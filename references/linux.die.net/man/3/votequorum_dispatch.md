---
title: votequorum_dispatch(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_dispatch"
---

# votequorum_dispatch(3) - Linux man page

## Name

votequorum_dispatch - Dispatches callbacks from the votequorum service

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_dispatch(votequorum_handle_t** *handle* **, votequorum_dispatch_t *** *dispatch_types* **);**

## Description

The **votequorum_dispatch** function is used to dispatch configuration changes.

Each application may have several connections to the votequorum API. Each application uses the *handle* argument to uniquely identify the connection.

The *dispatch_types* argument is used to identify the type of dispatch to execute. The possible types are defined by the structure:

: 
  ```
  typedef enum {
          CS_DISPATCH_ONE,
          CS_DISPATCH_ALL,
          CS_DISPATCH_BLOCKING
  } votequorum_dispatch_t;
  ```

The dispatch values have the following meanings:
**CS_DISPATCH_ONE**
: Dispatch at least one callback, blocking until the callback is dispatched.

**CS_DISPATCH_ALL**
: Dispatch all waiting callbacks without blocking to wait for any callbacks.

**CS_DISPATCH_BLOCKING**
: Dispatch all callbacks blocking indefinitely. This is used in a threaded program where a thread is created, and then votequorum_dispatch() is called immediately from the created thread to execute callbacks.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3),

## Referenced By

**[votequorum_context_get](https://linux.die.net/man/3/votequorum_context_get)** (3), **[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3), **[votequorum_getinfo](https://linux.die.net/man/3/votequorum_getinfo)** (3), **[votequorum_leaving](https://linux.die.net/man/3/votequorum_leaving)** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **[votequorum_setexpected](https://linux.die.net/man/3/votequorum_setexpected)** (3), **[votequorum_setvotes](https://linux.die.net/man/3/votequorum_setvotes)** (3)