---
title: libssh2_channel_forward_accept(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_forward_accept"
---

# libssh2_channel_forward_accept(3) - Linux man page

## Name

libssh2_channel_forward_accept - accept a queued connection

## Synopsis

#include <libssh2.h>

LIBSSH2_CHANNEL * libssh2_channel_forward_accept(LIBSSH2_LISTENER *listener);

## Description

*listener* is a forwarding listener instance as returned by *****[libssh2_channel_forward_listen_ex](https://linux.die.net/man/3/libssh2_channel_forward_listen_ex)** (3)*** .

## Return Value

A newly allocated channel instance or NULL on failure.

## Errors

When this function returns NULL use ***[libssh2_session_last_errno](https://linux.die.net/man/3/libssh2_session_last_errno)** (3)* to extract the error code. If that code is *LIBSSH2_ERROR_EAGAIN* , the session is set to do non-blocking I/O but the call would block.

## See Also

*****[libssh2_channel_forward_listen_ex](https://linux.die.net/man/3/libssh2_channel_forward_listen_ex)** (3)***