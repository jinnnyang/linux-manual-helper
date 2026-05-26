---
title: "cpg_leave(3): Leave group in CPG library - Linux man page"
source: "https://linux.die.net/man/3/cpg_leave"
---

# cpg_leave(3) - Linux man page

## Name

cpg_leave - Leave a group in the CPG library

## Synopsis

**#include <corosync/cpg.h>**

**int cpg_leave(cpg_handle_t** *handle* **, struct cpg_name *** *group* **);**

## Description

The **cpg_leave** function is used to leave a group. Once a group has been left the process will no longer receive messages or notifications about events in that group. Note that a process is only deemed to have left the group once it has been notified (by its confchg callback) that is has left. So expect to receive at least one confchg callback after calling this function.

The argument *group* is used to specify the group to leave. It is currently ignored as only one group can be joined per handle. It is included here for to allow for future development.

## Return Value

This call returns the CPG_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[cpg_overview](https://linux.die.net/man/8/cpg_overview)** (8), **[cpg_initialize](https://linux.die.net/man/3/cpg_initialize)** (3), **[cpg_finalize](https://linux.die.net/man/3/cpg_finalize)** (3), **[cpg_fd_get](https://linux.die.net/man/3/cpg_fd_get)** (3), **[cpg_dispatch](https://linux.die.net/man/3/cpg_dispatch)** (3), **[cpg_join](https://linux.die.net/man/3/cpg_join)** (3), **cpg_leave** (3), **[cpg_mcast_joined](https://linux.die.net/man/3/cpg_mcast_joined)** (3), **[cpg_membership_get](https://linux.die.net/man/3/cpg_membership_get)** (3) **[cpg_zcb_alloc](https://linux.die.net/man/3/cpg_zcb_alloc)** (3) **[cpg_zcb_free](https://linux.die.net/man/3/cpg_zcb_free)** (3) **[cpg_zcb_mcast_joined](https://linux.die.net/man/3/cpg_zcb_mcast_joined)** (3) **[cpg_context_get](https://linux.die.net/man/3/cpg_context_get)** (3) **[cpg_context_set](https://linux.die.net/man/3/cpg_context_set)** (3) **[cpg_local_get](https://linux.die.net/man/3/cpg_local_get)** (3)

## Referenced By

**[cpg_model_initialize](https://linux.die.net/man/3/cpg_model_initialize)** (3)