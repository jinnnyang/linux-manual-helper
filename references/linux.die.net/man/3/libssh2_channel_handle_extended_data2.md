---
title: libssh2_channel_handle_extended_data2(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_handle_extended_data2"
---

# libssh2_channel_handle_extended_data2(3) - Linux man page

## Name

libssh2_channel_handle_extended_data2 - set extended data handling mode

## Synopsis

#include <libssh2.h>

int libssh2_channel_handle_extended_data2(LIBSSH2_CHANNEL *channel, int ignore_mode);

## Description

*channel* - Active channel stream to change extended data handling on.

*ignore_mode* - One of the three LIBSSH2_CHANNEL_EXTENDED_DATA_* Constants.  
**LIBSSH2_CHANNEL_EXTENDED_DATA_NORMAL** : Queue extended data for eventual reading  
**LIBSSH2_CHANNEL_EXTENDED_DATA_MERGE** : Treat extended data and ordinary data the same. Merge all substreams such that calls to *****[libssh2_channel_read](https://linux.die.net/man/3/libssh2_channel_read)** (3)*** will pull from all substreams on a first-in/first-out basis.  
**LIBSSH2_CHANNEL_EXTENDED_DATA_IGNORE** : Discard all extended data as it arrives.

Change how a channel deals with extended data packets. By default all extended data is queued until read by *****[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)***

## Return Value

Return 0 on success or LIBSSH2_ERROR_EAGAIN when it would otherwise block.

## See Also

*****[libssh2_channel_handle_extended_data](https://linux.die.net/man/3/libssh2_channel_handle_extended_data)** (3) **[libssh2_channel_read_ex](https://linux.die.net/man/3/libssh2_channel_read_ex)** (3)***

## Referenced By

**[libssh2_channel_ignore_extended_data](https://linux.die.net/man/3/libssh2_channel_ignore_extended_data)** (3)