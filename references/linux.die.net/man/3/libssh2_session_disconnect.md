---
title: libssh2_session_disconnect(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_session_disconnect"
---

# libssh2_session_disconnect(3) - Linux man page

## Name

libssh2_session_disconnect - convenience macro for ***[libssh2_session_disconnect_ex](https://linux.die.net/man/3/libssh2_session_disconnect_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_session_disconnect(LIBSSH2_SESSION *session, const char *description);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_session_disconnect_ex](https://linux.die.net/man/3/libssh2_session_disconnect_ex)** (3)* .

## Return Value

See ***[libssh2_session_disconnect_ex](https://linux.die.net/man/3/libssh2_session_disconnect_ex)** (3)*

## Errors

See ***[libssh2_session_disconnect_ex](https://linux.die.net/man/3/libssh2_session_disconnect_ex)** (3)*

## See Also

*****[libssh2_session_disconnect_ex](https://linux.die.net/man/3/libssh2_session_disconnect_ex)** (3)***