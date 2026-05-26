---
title: libssh2_channel_read(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_read"
---

# libssh2_channel_read(3) - Linux man page

## Name

libssh2_channel_read - convenience macro for ***[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

ssize_t libssh2_channel_read(LIBSSH2_CHANNEL *channel, char *buf, size_t buflen);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)* .

## Return Value

See ***[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)*

## Errors

See ***[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)*

## See Also

*****[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)***

## Referenced By

**[libssh2_channel_handle_extended_data](https://linux.die.net/man/3/libssh2_channel_handle_extended_data)** (3), **[libssh2_channel_handle_extended_data2](https://linux.die.net/man/3/libssh2_channel_handle_extended_data2)** (3)