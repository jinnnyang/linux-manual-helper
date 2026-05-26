---
title: votequorum_fd_get(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_fd_get"
---

# votequorum_fd_get(3) - Linux man page

## Name

votequorum_fd_get - Dispatches callbacks from the votequorum service

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_fd_get(votequorum_handle_t** *handle* **, int *** *fd* **);**

## Description

The **votequorum_fd_get** function is used to retrieve the file descriptor that may be used with the poll system call to determine when ****[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3)** won't block. The *handle* argument may not be used directly with **poll** because it is not the file descriptor, but instead an internal identifier used by the votequorum library.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **votequorum_fd_get** (3),

## Referenced By

**[votequorum_context_get](https://linux.die.net/man/3/votequorum_context_get)** (3), **[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3), **[votequorum_getinfo](https://linux.die.net/man/3/votequorum_getinfo)** (3), **[votequorum_leaving](https://linux.die.net/man/3/votequorum_leaving)** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **[votequorum_setexpected](https://linux.die.net/man/3/votequorum_setexpected)** (3), **[votequorum_setvotes](https://linux.die.net/man/3/votequorum_setvotes)** (3)