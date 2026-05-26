---
title: libssh2_sftp_opendir(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_opendir"
---

# libssh2_sftp_opendir(3) - Linux man page

## Name

libssh2_sftp_opendir - convenience macro for ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

LIBSSH2_SFTP_HANDLE * libssh2_sftp_opendir(LIBSSH2_SFTP *sftp, const char *path);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*

## Errors

See ***[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*

## See Also

*****[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)***

## Referenced By

**[libssh2_sftp_close_handle](https://linux.die.net/man/3/libssh2_sftp_close_handle)** (3)