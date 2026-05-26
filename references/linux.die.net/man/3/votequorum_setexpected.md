---
title: votequorum_setexpected(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_setexpected"
---

# votequorum_setexpected(3) - Linux man page

## Name

votequorum_setexpected - Sets the expected votes for the cluster

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_setexpected(votequorum_handle_t** *handle* **, int** *expected_votes* **);**

## Description

The **votequorum_setexpected** function is used to change the expected votes in the cluster. Expected votes is used to calculate quorum and should normally be the total number of votes that will exist when all the expected nodes are joined. Quorum will usually be half of this (rounded up).  
It is not possible to set expected votes up so that it makes the cluster inquorate using this command.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3),