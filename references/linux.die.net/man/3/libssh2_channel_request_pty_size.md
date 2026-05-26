---
title: libssh2_channel_request_pty_size(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_request_pty_size"
---

# libssh2_channel_request_pty_size(3) - Linux man page

## Name

libssh2_channel_request_pty_size - convenience macro for ***[libssh2_channel_request_pty_size_ex](https://linux.die.net/man/3/libssh2_channel_request_pty_size_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_channel_request_pty_size(LIBSSH2_CHANNEL *channel, int width, int height);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_request_pty_size_ex](https://linux.die.net/man/3/libssh2_channel_request_pty_size_ex)** (3)* .

## Return Value

See ***[libssh2_channel_request_pty_size_ex](https://linux.die.net/man/3/libssh2_channel_request_pty_size_ex)** (3)*

## Errors

See ***[libssh2_channel_request_pty_size_ex](https://linux.die.net/man/3/libssh2_channel_request_pty_size_ex)** (3)*

## See Also

*****[libssh2_channel_request_pty_size_ex](https://linux.die.net/man/3/libssh2_channel_request_pty_size_ex)** (3)***