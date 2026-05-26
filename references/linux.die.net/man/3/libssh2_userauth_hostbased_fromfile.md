---
title: libssh2_userauth_hostbased_fromfile(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile"
---

# libssh2_userauth_hostbased_fromfile(3) - Linux man page

## Name

libssh2_userauth_hostbased_fromfile - convenience macro for ***[libssh2_userauth_hostbased_fromfile_ex](https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile_ex)** (3)* calls

## Synopsis

#include <libssh2.h>

int libssh2_userauth_hostbased_fromfile(LIBSSH2_SESSION *session, const char *username, const char *publickey, const char *privatekey, const char *passphrase, const char *hostname);

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_userauth_hostbased_fromfile_ex](https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile_ex)** (3)* .

## Return Value

See ***[libssh2_userauth_hostbased_fromfile_ex](https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile_ex)** (3)*

## Errors

See ***[libssh2_userauth_hostbased_fromfile_ex](https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile_ex)** (3)*

## See Also

*****[libssh2_userauth_hostbased_fromfile_ex](https://linux.die.net/man/3/libssh2_userauth_hostbased_fromfile_ex)** (3)***