---
title: libssh2_session_last_errno(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_session_last_errno"
---

# libssh2_session_last_errno(3) - Linux man page

## Name

libssh2_session_last_errno - get the most recent error number

## Synopsis

#include <libssh2.h>

int libssh2_session_last_errno(LIBSSH2_SESSION *session);

## Description

*session* - Session instance as returned by *****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

Determine the most recent error condition.

## Return Value

Numeric error code corresponding to the the Error Code constants.

## See Also

*****[libssh2_session_last_error](https://linux.die.net/man/3/libssh2_session_last_error)** (3)***

## Referenced By

**[libssh2_channel_forward_accept](https://linux.die.net/man/3/libssh2_channel_forward_accept)** (3)