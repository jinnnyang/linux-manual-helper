---
title: libssh2_channel_wait_eof(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_wait_eof"
---

# libssh2_channel_wait_eof(3) - Linux man page

## Name

libssh2_channel_wait_eof - wait for the remote to reply to an EOF request

## Synopsis

#include <libssh2.h>

int libssh2_channel_wait_eof(LIBSSH2_CHANNEL *channel);

## Description

Wait for the remote end to acknowledge an EOF request.

## Return Value

Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it isn't really a failure per se.

## See Also

*****[libssh2_channel_send_eof](https://linux.die.net/man/3/libssh2_channel_send_eof)** (3) **[libssh2_channel_eof](https://linux.die.net/man/3/libssh2_channel_eof)** (3)***

## Referenced By

**[libssh2_channel_wait_closed](https://linux.die.net/man/3/libssh2_channel_wait_closed)** (3)