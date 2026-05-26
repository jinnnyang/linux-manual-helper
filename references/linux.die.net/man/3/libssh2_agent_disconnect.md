---
title: libssh2_agent_disconnect(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_agent_disconnect"
---

# libssh2_agent_disconnect(3) - Linux man page

## Name

libssh2_agent_disconnect - close a connection to an ssh-agent

## Synopsis

#include <libssh2.h>

int libssh2_agent_disconnect(LIBSSH2_AGENT *agent);

## Description

Close a connection to an ssh-agent.

## Return Value

Returns 0 if succeeded, or a negative value for error.

## Availability

Added in libssh2 1.2

## See Also

*****[libssh2_agent_connect](https://linux.die.net/man/3/libssh2_agent_connect)** (3) **[libssh2_agent_free](https://linux.die.net/man/3/libssh2_agent_free)** (3)***