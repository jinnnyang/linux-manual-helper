---
title: libssh2_session_last_error(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_session_last_error"
---

# libssh2_session_last_error(3) - Linux man page

## Name

libssh2_session_last_error - get the most recent error

## Synopsis

#include <libssh2.h>

int libssh2_session_last_error(LIBSSH2_SESSION *session, char **errmsg, int *errmsg_len, int want_buf);

## Description

*session* - Session instance as returned by *****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

*errmsg* - If not NULL, is populated by reference with the human readable form of the most recent error message.

*errmsg_len* - If not NULL, is populated by reference with the length of errmsg. (The string is NUL-terminated, so the length is only useful as an optimization, to avoid calling strlen.)

*want_buf* - If set to a non-zero value, "ownership" of the errmsg buffer will be given to the calling scope. If necessary, the errmsg buffer will be duplicated.

Determine the most recent error condition and its cause.

## Return Value

Numeric error code corresponding to the the Error Code constants.

## See Also

*****[libssh2_session_last_errno](https://linux.die.net/man/3/libssh2_session_last_errno)** (3)***