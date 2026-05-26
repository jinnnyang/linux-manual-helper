---
title: "libssh2_agent_free(3): free ssh-agent handle - Linux man page"
source: "https://linux.die.net/man/3/libssh2_agent_free"
---

# libssh2_agent_free(3) - Linux man page

## Name

libssh2_agent_free - free an ssh-agent handle

## Synopsis

#include <libssh2.h>

void libssh2_agent_free(LIBSSH2_AGENT *agent);

## Description

Free an ssh-agent handle. This function also frees the internal collection of public keys.

## Return Value

None.

## Availability

Added in libssh2 1.2

## See Also

*****[libssh2_agent_init](https://linux.die.net/man/3/libssh2_agent_init)** (3) **[libssh2_agent_disconnect](https://linux.die.net/man/3/libssh2_agent_disconnect)** (3)***