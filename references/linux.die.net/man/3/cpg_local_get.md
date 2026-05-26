---
title: "cpg_local_get(3): Returns local node id - Linux man page"
source: "https://linux.die.net/man/3/cpg_local_get"
---

# cpg_local_get(3) - Linux man page

## Name

cpg_local_get - Returns the local node id

## Synopsis

**#include <corosync/cpg.h>**

**int cpg_local_get(cpg_handle_t** *handle* **, unsigned int *** *local_nodeid* **);**

## Description

The **cpg_local_get** function is used to determine the local node's identifier. The argument *handle* is used to reference the cpg instantiation. The argument *local_nodeid* will return the 32 bit node id.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **[cpg_fd_get](https://linux.die.net/man/3/cpg_fd_get)** (3), **[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **[cpg_leave](https://linux.die.net/man/3/cpg_leave)** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **[cpg_zcb_alloc](https://linux.die.net/man/3/cpg_zcb_alloc)** (3) **[cpg_zcb_free](https://linux.die.net/man/3/cpg_zcb_free)** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **cpg_local_get** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)