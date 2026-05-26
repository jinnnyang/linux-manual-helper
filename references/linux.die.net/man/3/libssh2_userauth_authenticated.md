---
title: libssh2_userauth_authenticated(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_userauth_authenticated"
---

# libssh2_userauth_authenticated(3) - Linux man page

## Name

libssh2_userauth_authenticated - return authentication status

## Synopsis

#include <libssh2.h>

int libssh2_userauth_authenticated(LIBSSH2_SESSION *session);

## Description

*session* - Session instance as returned by *****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

Indicates whether or not the named session has been successfully authenticated.

## Return Value

Returns 1 if authenticated and 0 if not.

## See Also

*****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

## Referenced By

**[libssh2_userauth_list](https://linux.die.net/man/3/libssh2_userauth_list)** (3)