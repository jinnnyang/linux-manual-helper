---
title: libssh2_channel_setenv(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_setenv"
---

# libssh2_channel_setenv(3) - Linux man page

## Name

libssh2_channel_setenv - convenience macro for ***[libssh2_channel_setenv_ex](https://linux.die.net/man/3/libssh2_channel_setenv_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_channel_setenv(LIBSSH2_CHANNEL *channel, const char *varname, const char *value);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_setenv_ex](https://linux.die.net/man/3/libssh2_channel_setenv_ex)** (3)* .

## Return Value

See ***[libssh2_channel_setenv_ex](https://linux.die.net/man/3/libssh2_channel_setenv_ex)** (3)*

## Errors

See ***[libssh2_channel_setenv_ex](https://linux.die.net/man/3/libssh2_channel_setenv_ex)** (3)*

## See Also

*****[libssh2_channel_setenv_ex](https://linux.die.net/man/3/libssh2_channel_setenv_ex)** (3)***