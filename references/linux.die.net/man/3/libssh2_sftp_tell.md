---
title: libssh2_sftp_tell(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_tell"
---

# libssh2_sftp_tell(3) - Linux man page

## Name

libssh2_sftp_tell - get the current read/write position indicator for a file

## Synopsis

#include <libssh2.h> #include <libssh2_sftp.h>

size_t libssh2_sftp_tell(LIBSSH2_SFTP_HANDLE *handle);

## Description

*handle* - SFTP File Handle as returned by *****[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*** .

Returns the current offset of the file handle's internal pointer. Note that this is now deprecated. Use the newer *****[libssh2_sftp_tell64](https://linux.die.net/man/3/libssh2_sftp_tell64)** (3)*** instead!

## Return Value

Current offset from beginning of file in bytes.

## See Also

*****[libssh2_sftp_open_ex](https://linux.die.net/man/3/libssh2_sftp_open_ex)** (3)*** **,** *****[libssh2_sftp_tell64](https://linux.die.net/man/3/libssh2_sftp_tell64)** (3)***