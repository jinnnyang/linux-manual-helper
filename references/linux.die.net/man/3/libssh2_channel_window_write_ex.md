---
title: libssh2_channel_window_write_ex(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_window_write_ex"
---

# libssh2_channel_window_write_ex(3) - Linux man page

## Name

libssh2_channel_window_write_ex - Check the status of the write window

## Synopsis

#include <libssh2.h>

unsigned long libssh2_channel_window_write_ex(LIBSSH2_CHANNEL *channel, unsigned long *window_size_initial)

## Description

Check the status of the write window Returns the number of bytes which may be safely writen on the channel without blocking. 'window_size_initial' (if passed) will be populated with the size of the initial window as defined by the channel_open request

## Return Value

Number of bytes which may be safely writen on the channel without blocking.

## Errors

## See Also

*****[libssh2_channel_window_read_ex](https://linux.die.net/man/3/libssh2_channel_window_read_ex)** (3)*** **,** *****[libssh2_channel_receive_window_adjust](https://linux.die.net/man/3/libssh2_channel_receive_window_adjust)** (3)***

## Referenced By

**[libssh2_channel_window_write](https://linux.die.net/man/3/libssh2_channel_window_write)** (3)