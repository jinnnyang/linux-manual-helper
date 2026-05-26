---
title: evs_fd_get(3) - Linux man page
source: "https://linux.die.net/man/3/evs_fd_get"
---

# evs_fd_get(3) - Linux man page

## Name

evs_fd_get - Dispatches callbacks from the EVS service

## Synopsis

**#include <corosync/evs.h>**

**int evs_fd_get(evs_handle_t** *handle* **, int *** *fd* **);**

## Description

The **evs_fd_get** function is used to retrieve the file descriptor that may be used with the poll system call to determine when ****[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3)** won't block. The *handle* argument may not be used directly with **poll** because it is not the file descriptor, but instead an internal identifier used by the EVS library.

## Return Value

This call returns the EVS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[evs_overview](https://linux.die.net/man/8/evs_overview)** (8), **[evs_initialize](https://linux.die.net/man/3/evs_initialize)** (3), **[evs_finalize](https://linux.die.net/man/3/evs_finalize)** (3), **[evs_dispatch](https://linux.die.net/man/3/evs_dispatch)** (3), **[evs_join](https://linux.die.net/man/3/evs_join)** (3), **[evs_leave](https://linux.die.net/man/3/evs_leave)** (3), **[evs_mcast_joined](https://linux.die.net/man/3/evs_mcast_joined)** (3), **[evs_mcast_groups](https://linux.die.net/man/3/evs_mcast_groups)** (3), **[evs_membership_get](https://linux.die.net/man/3/evs_membership_get)** (3) **[evs_context_get](https://linux.die.net/man/3/evs_context_get)** (3) **[evs_context_set](https://linux.die.net/man/3/evs_context_set)** (3)