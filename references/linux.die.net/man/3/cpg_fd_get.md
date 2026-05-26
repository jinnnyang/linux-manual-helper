---
title: cpg_fd_get(3) - Linux man page
source: "https://linux.die.net/man/3/cpg_fd_get"
---

# cpg_fd_get(3) - Linux man page

## Name

cpg_fd_get - Dispatches callbacks from the CPG service

## Synopsis

**#include <corosync/cpg.h>**

**int cpg_fd_get(cpg_handle_t** *handle* **, int *** *fd* **);**

## Description

The **cpg_fd_get** function is used to retrieve the file descriptor that may be used with the poll system call to determine when ****[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3)** won't block. The *handle* argument may not be used directly with **poll** because it is not the file descriptor, but instead an internal identifier used by the CPG library.

## Return Value

This call returns the CPG_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **cpg_fd_get** (3), **[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **[cpg_leave](https://linux.die.net/man/3/cpg_leave)** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **[cpg_zcb_alloc](https://linux.die.net/man/3/cpg_zcb_alloc)** (3) **[cpg_zcb_free](https://linux.die.net/man/3/cpg_zcb_free)** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **[cpg_local_get](https://linux.die.net/man/3/cpg_local_get)** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)