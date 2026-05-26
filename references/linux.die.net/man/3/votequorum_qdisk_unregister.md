---
title: votequorum_qdisk_unregister(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_qdisk_unregister"
---

# votequorum_qdisk_unregister(3) - Linux man page

## Name

votequorum_qdisk_unregister - Unregisters a new quorum device

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_qdisk_unregister(votequorum_handle_t** *handle* **);**

## Description

The **votequorum_qdisk_unregister** unregisters a quorum device. Any votes it had will be removed from the cluster. Not that this could make the cluster inquorate.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **votequorum_qdisk_unregister** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3),

## Referenced By

**[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3)