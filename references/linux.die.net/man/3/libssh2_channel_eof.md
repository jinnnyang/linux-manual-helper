---
title: libssh2_channel_eof(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_eof"
---

# libssh2_channel_eof(3) - Linux man page

## Name

libssh2_channel_eof - check a channel's EOF status

## Synopsis

#include <libssh2.h>

int libssh2_channel_eof(LIBSSH2_CHANNEL *channel);

## Description

*channel* - active channel stream to set closed status on.

Check if the remote host has sent an EOF status for the selected stream.

## Return Value

Returns 1 if the remote host has sent EOF, otherwise 0. Negative on failure.

## See Also

*****[libssh2_channel_close](https://linux.die.net/man/3/libssh2_channel_close)** (3)***

## Referenced By

**[libssh2_channel_send_eof](https://linux.die.net/man/3/libssh2_channel_send_eof)** (3), **[libssh2_channel_wait_closed](https://linux.die.net/man/3/libssh2_channel_wait_closed)** (3), **[libssh2_channel_wait_eof](https://linux.die.net/man/3/libssh2_channel_wait_eof)** (3)