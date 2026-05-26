---
title: libssh2_channel_send_eof(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_send_eof"
---

# libssh2_channel_send_eof(3) - Linux man page

## Name

libssh2_channel_send_eof - send EOF to remote server

## Synopsis

#include <libssh2.h>

int libssh2_channel_send_eof(LIBSSH2_CHANNEL *channel);

## Description

Tell the remote host that no further data will be sent on the specified channel. Processes typically interpret this as a closed stdin descriptor.

## Return Value

Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it isn't really a failure per se.

## Errors

*LIBSSH2_ERROR_SOCKET_SEND* - Unable to send data on socket.

## See Also

*****[libssh2_channel_wait_eof](https://linux.die.net/man/3/libssh2_channel_wait_eof)** (3) **[libssh2_channel_eof](https://linux.die.net/man/3/libssh2_channel_eof)** (3)***

## Referenced By

**[libssh2_channel_wait_closed](https://linux.die.net/man/3/libssh2_channel_wait_closed)** (3)