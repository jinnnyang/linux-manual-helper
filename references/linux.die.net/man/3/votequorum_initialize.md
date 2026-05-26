---
title: votequorum_initialize(3) - Linux man page
source: "https://linux.die.net/man/3/votequorum_initialize"
---

# votequorum_initialize(3) - Linux man page

## Name

votequorum_initialize - Create a new connection to the VoteQuorum service

## Synopsis

**#include <corosync/votequorum.h>**

**int votequorum_initialize(votequorum_handle_t *** *handle* **, votequorum_callbacks_t *** *callbacks* **);**

## Description

The **votequorum_initialize** function is used to initialize a connection to the vote-based quorum database API.

Each application may have several connections to the votequorum API. Each application uses the *handle* argument to uniquely identify the connection. The *handle* argument is then used in other function calls to identify the connection to be used for communication with the votequorum service.

Every time the voting configuraton changes (eg a node joins or leave the cluster), the callback is called. The callback function is described by the following type definitions:

typedef void (*votequorum_notification_fn_t) (

votequorum_handle_t handle,

uint64_t context,

uint32_t quorate,

uint32_t node_list_entries,

votequorum_node_t node_list[]

);

The *callbacks* argument is of the type:

```
typedef struct {
votequorum_notification_fn_t votequorum_notify_fn;
} votequorum_callbacks_t;
```

When a configuration change occurs, the callback is called from the **votequorum_dispatch()** function.

## Return Value

This call returns the CS_OK value if successful, otherwise an error is returned.

## Bugs

Callbacks are not support at the moment.

## Errors

The errors are undocumented.

## See Also

**[votequorum_overview](https://linux.die.net/man/8/votequorum_overview)** (8), **[votequorum_finalize](https://linux.die.net/man/3/votequorum_finalize)** (3), **[votequorum_fd_get](https://linux.die.net/man/3/votequorum_fd_get)** (3), **[votequorum_dispatch](https://linux.die.net/man/3/votequorum_dispatch)** (3),

## Referenced By

**[votequorum_context_get](https://linux.die.net/man/3/votequorum_context_get)** (3), **[votequorum_context_set](https://linux.die.net/man/3/votequorum_context_set)** (3), **[votequorum_leaving](https://linux.die.net/man/3/votequorum_leaving)** (3), **[votequorum_qdisk_getinfo](https://linux.die.net/man/3/votequorum_qdisk_getinfo)** (3), **[votequorum_qdisk_poll](https://linux.die.net/man/3/votequorum_qdisk_poll)** (3), **[votequorum_qdisk_register](https://linux.die.net/man/3/votequorum_qdisk_register)** (3), **[votequorum_qdisk_unregister](https://linux.die.net/man/3/votequorum_qdisk_unregister)** (3), **[votequorum_setexpected](https://linux.die.net/man/3/votequorum_setexpected)** (3), **[votequorum_setvotes](https://linux.die.net/man/3/votequorum_setvotes)** (3)