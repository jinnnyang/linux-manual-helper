---
title: cpg_zcb_alloc(3) - Linux man page
source: "https://linux.die.net/man/3/cpg_zcb_alloc"
---

# cpg_zcb_alloc(3) - Linux man page

## Name

cpg_zcb_alloc - Allocates a zero copy buffer **#include <corosync/cpg.h>**

**int cpg_zcb_alloc(cpg_handle_t** *handle* **, size_t** *size* **, void **** *buffer* **);**

## Description

The **cpg_zcb_alloc** function will allocate a zero copy buffer for use with the ****[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3)** funtion. This buffer should not be used in another thread while a cpg_zcb_mcast_joined operation is taking place on the buffer. The buffer is allocated via operating system mechanisms to avoid copying in the IPC layer.

The argument *handle* describes the handle on which the buffer will be allocated.

The argument *size* requests a buffer of size be allocated.

The *buffer* argument is set to the buffer address that is allocated by this operatoin.

## Return Value

This call returns the CPG_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **[cpg_fd_get](https://linux.die.net/man/3/cpg_fd_get)** (3), **[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **[cpg_leave](https://linux.die.net/man/3/cpg_leave)** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **cpg_zcb_alloc** (3) **[cpg_zcb_free](https://linux.die.net/man/3/cpg_zcb_free)** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **[cpg_local_get](https://linux.die.net/man/3/cpg_local_get)** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)