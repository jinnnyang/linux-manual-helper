---
title: evs_finalize(3) - Linux man page
source: "https://linux.die.net/man/3/evs_finalize"
---

# evs_finalize(3) - Linux man page

## Name

evs_finalize - Terminate a connection to the EVS service

## Synopsis

**#include <corosync/evs.h>**

**int evs_finalize(evs_handle_t** *handle* **);**

## Description

The **evs_finalize** function is used to close a connection to the extended virtual synchrony API. Once the connection is finalized, the handle may not be used again by applications. No more callbacks will be dispatched from the **evs_dispatch function.**

## Return Value

This call returns the EVS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_fd_get](https://linux.die.net/man/3/evs_fd_get)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_leave](https://linux.die.net/man/3/evs_leave)** (3), **[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3), **[evs_mcast_groups](https://linux.die.net/man/3/evs_mcast_groups)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **[evs_context_set](https://linux.die.net/man/3/evs_context_set)** (3)