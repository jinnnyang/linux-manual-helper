---
title: libssh2_sftp_shutdown(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_shutdown"
---

# libssh2_sftp_shutdown(3) - Linux man page

## Name

libssh2_sftp_shutdown - shut down an SFTP session

## Synopsis

#include <libssh2.h> #include <libssh2_sftp.h>

int libssh2_sftp_shutdown(LIBSSH2_SFTP *sftp);

## Description

*sftp* - SFTP instance as returned by *****[libssh2_sftp_init](https://linux.die.net/man/3/libssh2_sftp_init)** (3)***

Destroys a previously initialized SFTP session and frees all resources associated with it.

## Return Value

Return 0 on success or negative on failure. It returns LIBSSH2_ERROR_EAGAIN when it would otherwise block. While LIBSSH2_ERROR_EAGAIN is a negative number, it isn't really a failure per se.

## See Also

*****[libssh2_sftp_init](https://linux.die.net/man/3/libssh2_sftp_init)** (3)***