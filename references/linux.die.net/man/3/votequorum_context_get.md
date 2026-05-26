---
title: votequorum_context_get(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_context_get"
---

# votequorum_context_get(3) - Linux man page

## Name

votequorum_context_get - Gets the context variable for a VOTEQUORUM instance

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_context_get(votequorum_handle_t** *handle* **, void **** *context* **);**

## Description

The **votequorum_context_get** function is used to retrieve the context variable previously stored using ****[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3)**

## Return Value

This call returns the VOTEQUORUM_OK value if successful, otherwise an error is returned.

## Errors

The errors are undocumented.

## See Also

**[votequorum_initialize](https://linux.die.net/man/3/votequorum_initialize)** (3), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3), **votequorum_context_get** (3), **[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3),

## Referenced By

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8)