---
title: libssh2_session_abstract(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_session_abstract"
---

# libssh2_session_abstract(3) - Linux man page

## Name

libssh2_session_abstract - return a pointer to a session's abstract pointer

## Synopsis

#include <libssh2.h>

void ** libssh2_session_abstract(LIBSSH2_SESSION *session);

## Description

*session* - Session instance as returned by *****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

Return a pointer to where the abstract pointer provided to *****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)*** is stored. By providing a doubly de-referenced pointer, the internal storage of the session instance may be modified in place.

## Return Value

A pointer to session internal storage whos contents point to previously provided abstract data.

## See Also

*****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***