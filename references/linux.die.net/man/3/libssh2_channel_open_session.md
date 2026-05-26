---
title: libssh2_channel_open_session(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_open_session"
---

# libssh2_channel_open_session(3) - Linux man page

## Name

libssh2_channel_open_session - convenience macro for ***[libssh2_channel_open_ex](https://linux.die.net/man/3/libssh2_channel_open_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

LIBSSH2_CHANNEL * libssh2_channel_open_session(LIBSSH2_SESSION *session);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_open_ex](https://linux.die.net/man/3/libssh2_channel_open_ex)** (3)* .

## Return Value

See ***[libssh2_channel_open_ex](https://linux.die.net/man/3/libssh2_channel_open_ex)** (3)*

## Errors

See ***[libssh2_channel_open_ex](https://linux.die.net/man/3/libssh2_channel_open_ex)** (3)*

## See Also

*****[libssh2_channel_open_ex](https://linux.die.net/man/3/libssh2_channel_open_ex)** (3)***