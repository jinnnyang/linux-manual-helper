---
title: votequorum_setvotes(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_setvotes"
---

# votequorum_setvotes(3) - Linux man page

## Name

votequorum_setvotes - Sets the number of votes for a node

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_setexpected(votequorum_handle_t** *handle* **, unsigned int** *nodeid* **, int** *votes* **);**

## Description

The **votequorum_setvotes** is used to change the number of votes that a node has. Note that it is not possible, using this function, to change the number of node votes such that the cluster goes inquorate.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3),