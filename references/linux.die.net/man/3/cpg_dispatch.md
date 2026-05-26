---
title: cpg_dispatch(3) - Linux man page
source: "https://linux.die.net/man/3/cpg_dispatch"
---

# cpg_dispatch(3) - Linux man page

## Name

cpg_dispatch - Dispatches callbacks from the CPG service

## Synopsis

**#include <corosync/cpg.h>**

**int cpg_dispatch(cpg_handle_t** *handle* **, cpg_dispatch_t *** *dispatch_types* **);**

## Description

The **cpg_dispatch** function is used to dispatch configuration changes or messages from the closed process groups API.

Each application may have several connections to the CPG API. Each application uses the *handle* argument to uniquely identify the connection.

The *dispatch_types* argument is used to identify the type of dispatch to execute. The possible types are defined by the structure:

: 
  ```
  typedef enum {
          CPG_DISPATCH_ONE,
          CPG_DISPATCH_ALL,
          CPG_DISPATCH_BLOCKING
  } cpg_dispatch_t;
  ```

The dispatch values have the following meanings:
**CPG_DISPATCH_ONE**
: Dispatch atleast one callback, blocking until the callback is dispatched.

**CPG_DISPATCH_ALL**
: Dispatch all waiting callbacks without blocking to wait for any callbacks.

**CPG_DISPATCH_BLOCKING**
: Dispatch all callbacks, blocking indefinitely. This is used in a threaded program where a thread is created, and then cpg_dispatch() is called immediately from the created thread to execute callbacks.

## Return Value

This call returns the CPG_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **[cpg_fd_get](https://linux.die.net/man/3/cpg_fd_get)** (3), **cpg_dispatch** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **[cpg_leave](https://linux.die.net/man/3/cpg_leave)** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **[cpg_zcb_alloc](https://linux.die.net/man/3/cpg_zcb_alloc)** (3) **[cpg_zcb_free](https://linux.die.net/man/3/cpg_zcb_free)** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **[cpg_local_get](https://linux.die.net/man/3/cpg_local_get)** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)