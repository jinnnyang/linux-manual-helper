---
title: "libssh2_agent_init(3): init ssh-agent handle - Linux man page"
source: "https://linux.die.net/man/3/libssh2_agent_init"
---

# libssh2_agent_init(3) - Linux man page

## Name

libssh2_agent_init - init an ssh-agent handle

## Synopsis

#include <libssh2.h>

LIBSSH2_AGENT *libssh2_agent_init(LIBSSH2_SESSION *session);

## Description

Init an ssh-agent handle. Returns the handle to an internal representation of an ssh-agent connection. After the successful initialization, an application can call *****[libssh2_agent_connect](https://linux.die.net/man/3/libssh2_agent_connect)** (3)*** to connect to a running ssh-agent.

Call *****[libssh2_agent_free](https://linux.die.net/man/3/libssh2_agent_free)** (3)*** to free the handle again after you're doing using it.

## Return Value

Returns a handle pointer or NULL if something went wrong. The returned handle is used as input to all other ssh-agent related functions libssh2 provides.

## Availability

Added in libssh2 1.2

## See Also

*****[libssh2_agent_connect](https://linux.die.net/man/3/libssh2_agent_connect)** (3) **[libssh2_agent_free](https://linux.die.net/man/3/libssh2_agent_free)** (3)***

## Referenced By

**[libssh2_agent_userauth](https://linux.die.net/man/3/libssh2_agent_userauth)** (3)