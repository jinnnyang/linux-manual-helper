---
title: libssh2_poll_channel_read(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_poll_channel_read"
---

# libssh2_poll_channel_read(3) - Linux man page

## Name

libssh2_poll_channel_read - check if data is available

## Synopsis

#include <libssh2.h>

int libssh2_poll_channel_read(LIBSSH2_CHANNEL *channel, int extended);

## Description

This function is deprecated. Do note use.

***libssh2_poll_channel_read** (3)* checks to see if data is available in the *channel* 's read buffer. No attempt is made with this method to see if packets are available to be processed. For full polling support, use ***[libssh2_poll](https://linux.die.net/man/3/libssh2_poll)** (3)* .

## Return Value

Returns 1 when data is available and 0 otherwise.

## See Also

*****[libssh2_poll](https://linux.die.net/man/3/libssh2_poll)** (3)***

## Referenced By

**[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)