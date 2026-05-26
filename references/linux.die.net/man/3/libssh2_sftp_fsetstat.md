---
title: libssh2_sftp_fsetstat(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_fsetstat"
---

# libssh2_sftp_fsetstat(3) - Linux man page

## Name

libssh2_sftp_fsetstat - convenience macro for ***[libssh2_sftp_fstat_ex](https://linux.die.net/man/3/libssh2_sftp_fstat_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_sftp_fsetstat(LIBSSH2_SFTP_HANDLE *handle, LIBSSH2_SFTP_ATTRIBUTES *attrs);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_fstat_ex](https://linux.die.net/man/3/libssh2_sftp_fstat_ex)** (3)* .

## Return Value

See ***[libssh2_sftp_fstat_ex](https://linux.die.net/man/3/libssh2_sftp_fstat_ex)** (3)*

## Errors

See ***[libssh2_sftp_fstat_ex](https://linux.die.net/man/3/libssh2_sftp_fstat_ex)** (3)*

## See Also

*****[libssh2_sftp_fstat_ex](https://linux.die.net/man/3/libssh2_sftp_fstat_ex)** (3)***