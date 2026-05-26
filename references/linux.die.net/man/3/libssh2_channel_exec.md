---
title: libssh2_channel_exec(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_exec"
---

# libssh2_channel_exec(3) - Linux man page

## Name

libssh2_channel_exec - convenience macro for ***[libssh2_channel_process_startup](https://linux.die.net/man/3/libssh2_channel_process_startup)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_channel_exec(LIBSSH2_CHANNEL *channel, const char *command);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_process_startup](https://linux.die.net/man/3/libssh2_channel_process_startup)** (3)* .

## Return Value

See ***[libssh2_channel_process_startup](https://linux.die.net/man/3/libssh2_channel_process_startup)** (3)*

## Errors

See ***[libssh2_channel_process_startup](https://linux.die.net/man/3/libssh2_channel_process_startup)** (3)*

## See Also

*****[libssh2_channel_process_startup](https://linux.die.net/man/3/libssh2_channel_process_startup)** (3)***