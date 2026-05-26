---
title: "libssh2_free(3): deallocate libssh2 memory - Linux man page"
source: "https://linux.die.net/man/3/libssh2_free"
---

# libssh2_free(3) - Linux man page

## Name

libssh2_free - deallocate libssh2 memory

## Synopsis

#include <libssh2.h>

void libssh2_free(LIBSSH2_SESSION *session, void *ptr);

## Description

Deallocate memory allocated by earlier call to libssh2 functions. It uses the memory allocation callbacks provided by the application, if any. Otherwise, this will just call free().

This function is mostly useful under Windows when libssh2 is linked to one run-time library and the application to another.

## Availability

Added in libssh2 1.2.8

## See Also

*****[libssh2_session_init_ex](https://linux.die.net/man/3/libssh2_session_init_ex)** (3)***

## Referenced By

**[libssh2_session_supported_algs](https://linux.die.net/man/3/libssh2_session_supported_algs)** (3)