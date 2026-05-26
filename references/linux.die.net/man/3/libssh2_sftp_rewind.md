---
title: libssh2_sftp_rewind(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_rewind"
---

# libssh2_sftp_rewind(3) - Linux man page

## Name

libssh2_sftp_rewind - convenience macro for ***[libssh2_sftp_seek64](https://linux.die.net/man/3/libssh2_sftp_seek64)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_sftp_rewind(LINBSSH2_SFTP_HANDLE *handle);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_sftp_seek64](https://linux.die.net/man/3/libssh2_sftp_seek64)** (3)* .

## Return Value

See ***[libssh2_sftp_seek64](https://linux.die.net/man/3/libssh2_sftp_seek64)** (3)*

## Errors

See ***[libssh2_sftp_seek64](https://linux.die.net/man/3/libssh2_sftp_seek64)** (3)*

## See Also

*****[libssh2_sftp_seek64](https://linux.die.net/man/3/libssh2_sftp_seek64)** (3)***