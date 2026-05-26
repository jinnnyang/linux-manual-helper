---
title: votequorum_finalize(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_finalize"
---

# votequorum_finalize(3) - Linux man page

## Name

votequorum_finalize - Terminate a connection to the votequorum service

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_finalize(votequorum_handle_t** *handle* **);**

## Description

The **votequorum_finalize** function is used to close a connection to the configuration dabatase API. Once the connection is finalized, the handle may not be used again by applications. No more callbacks will be dispatched from the **votequorum_dispatch function.**

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **votequorum_finalize** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3),

## Referenced By

**[votequorum_context_get](https://linux.die.net/man/3/votequorum_context_get)** (3), **[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3), **[votequorum_getinfo](https://linux.die.net/man/3/votequorum_getinfo)** (3), **[votequorum_leaving](https://linux.die.net/man/3/votequorum_leaving)** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **[votequorum_setexpected](https://linux.die.net/man/3/votequorum_setexpected)** (3), **[votequorum_setvotes](https://linux.die.net/man/3/votequorum_setvotes)** (3)