---
title: votequorum_qdisk_register(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_qdisk_register"
---

# votequorum_qdisk_register(3) - Linux man page

## Name

votequorum_qdisk_register - Registers a new quorum device

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_qdisk_register(votequorum_handle_t** *handle* **, char *** *name* **, unsigned int** *votes* **);**

## Description

The **votequorum_qdisk_register** is used to register a new quorum device. A quorum device is an external way of adding votes to a small cluster. The quorum device is, in effect, a pseudo node in the cluster that provide votes based on some external device, usually a shared disk partition or perhaps a network router.  
This call creates the device but does not mark it active. **votequorum_qdisk_poll** must be called for the votes to be included in the quorum calculation.  
Note that it is the responsibility of the quorum device subsystem (not provided as part of votequorum) to keep all nodes informed of the quorum device status.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3),