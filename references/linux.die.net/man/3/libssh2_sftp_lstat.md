---
title: libssh2_sftp_lstat(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_lstat"
---

# libssh2_sftp_lstat(3) - Linux man page

## Name

libssh2_sftp_lstat - convenience macro for ***[libssh2_sftp_stat_ex](https://linux.die.net/man/3/libssh2_sftp_stat_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_sftp_lstat(LIBSSH2_SFTP *sftp, const char *path, LIBSSH2_SFTP_ATTRIBUTES *attrs);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_stat_ex](https://linux.die.net/man/3/libssh2_sftp_stat_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_stat_ex](https://linux.die.net/man/3/libssh2_sftp_stat_ex)** (3)*

## Errors

See ***[libssh2_sftp_stat_ex](https://linux.die.net/man/3/libssh2_sftp_stat_ex)** (3)*

## See Also

*****[libssh2_sftp_stat_ex](https://linux.die.net/man/3/libssh2_sftp_stat_ex)** (3)***