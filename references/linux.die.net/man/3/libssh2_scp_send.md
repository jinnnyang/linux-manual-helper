---
title: libssh2_scp_send(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_scp_send"
---

# libssh2_scp_send(3) - Linux man page

## Name

libssh2_scp_send - convenience macro for ***[libssh2_scp_send_ex](https://linux.die.net/man/3/libssh2_scp_send_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

LIBSSH2_CHANNEL * libssh2_scp_send(LIBSSH2_SESSION *session, const char *path, int mode, size_t size);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_scp_send_ex](https://linux.die.net/man/3/libssh2_scp_send_ex)** (3)* .

## Return Value

See ***[libssh2_scp_send_ex](https://linux.die.net/man/3/libssh2_scp_send_ex)** (3)*

## Errors

See ***[libssh2_scp_send_ex](https://linux.die.net/man/3/libssh2_scp_send_ex)** (3)*

## See Also

*****[libssh2_scp_send_ex](https://linux.die.net/man/3/libssh2_scp_send_ex)** (3)***