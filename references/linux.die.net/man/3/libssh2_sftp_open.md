---
title: libssh2_sftp_open(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_open"
---

# libssh2_sftp_open(3) - Linux man page

## Name

libssh2_sftp_open - convenience macro for ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

LIBSSH2_SFTP_HANDLE * libssh2_sftp_open(LIBSSH2_SFTP *sftp, const char *path, unsigned long flags, long mode);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*

## Errors

See ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*

## See Also

*****[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)***