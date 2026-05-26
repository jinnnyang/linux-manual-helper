---
title: cpg_zcb_free(3) - Linux man page
source: "https://linux.die.net/man/3/cpg_zcb_free"
---

# cpg_zcb_free(3) - Linux man page

## Name

cpg_zcb_free - Frees a zero copy buffer **#include <corosync/cpg.h>**

**int cpg_zcb_fre(cpg_handle_t** *handle* **, void *** *buffer* **);**

## Description

The **cpg_zcb_free** function will free a zero copy buffer.

The argument *handle* describes the handle on which the buffer will be allocated.

The argument *buffer* is the zero copy buffer to free.

## Return Value

This call returns the CPG_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **[cpg_fd_get](https://linux.die.net/man/3/cpg_fd_get)** (3), **[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **[cpg_leave](https://linux.die.net/man/3/cpg_leave)** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **[cpg_zcb_alloc](https://linux.die.net/man/3/cpg_zcb_alloc)** (3) **cpg_zcb_free** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **[cpg_local_get](https://linux.die.net/man/3/cpg_local_get)** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)