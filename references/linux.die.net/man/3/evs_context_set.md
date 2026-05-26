---
title: evs_context_set(3) - Linux man page
source: "https://linux.die.net/man/3/evs_context_set"
---

# evs_context_set(3) - Linux man page

## Name

evs_context_set - Sets the context variable for a EVS instance

## Synopsis

**#include <corosync/evs.h>**

**int evs_context_set(evs_handle_t** *handle* **, void *** *context* **);**

## Description

The **evs_context_set** function is used to set the context variable for a evs instance. It has no meaning insire libevs itself and will not be touched by the library. It can be retrieved using ****[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3)**

## Return Value

This call returns the EVS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_finalize](https://linux.die.net/man/3/evs_finalize)** (3), **[evs_fd_get](https://linux.die.net/man/3/evs_fd_get)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_leave](https://linux.die.net/man/3/evs_leave)** (3), **[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3), **[evs_mcast_groups](https://linux.die.net/man/3/evs_mcast_groups)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **evs_context_set** (3)