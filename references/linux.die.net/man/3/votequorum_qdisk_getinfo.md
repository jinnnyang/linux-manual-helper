---
title: votequorum_qdisk_getinfo(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_qdisk_getinfo"
---

# votequorum_qdisk_getinfo(3) - Linux man page

## Name

votequorum_qdisk_getinfo - Get details of the quorum device

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_qdisk_getinfo(votequorum_handle_t** *handle* **, struct votequorum_qdisk_info** **info* **);**

## Description

The **votequorum_qdisk_getinfo** Returns information about the quorum device in the following structure:

: 
  ```
  struct votequorum_qdisk_info {
  ```
: 
  unsigned int votes;
  
  unsigned int state;
  
  char name[VOTEQUORUM_MAX_QDISK_NAME_LEN];
: };

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **votequorum_qdisk_getinfo** (3),

## Referenced By

**[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3)