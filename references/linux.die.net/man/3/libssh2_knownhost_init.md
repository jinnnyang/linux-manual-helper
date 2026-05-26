---
title: libssh2_knownhost_init(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_knownhost_init"
---

# libssh2_knownhost_init(3) - Linux man page

## Name

libssh2_knownhost_init - init a collection of known hosts

## Synopsis

#include <libssh2.h>

LIBSSH2_KNOWNHOSTS *libssh2_knownhost_init(LIBSSH2_SESSION *session);

## Description

Init a collection of known hosts for this session. Returns the handle to an internal representation of a known host collection.

Call *****[libssh2_knownhost_free](https://linux.die.net/man/3/libssh2_knownhost_free)** (3)*** to free the collection again after you're doing using it.

## Return Value

Returns a handle pointer or NULL if something went wrong. The returned handle is used as input to all other known host related functions libssh2 provides.

## Availability

Added in libssh2 1.2

## See Also

*****[libssh2_knownhost_free](https://linux.die.net/man/3/libssh2_knownhost_free)** (3) **[libssh2_knownhost_add](https://linux.die.net/man/3/libssh2_knownhost_add)** (3) **[libssh2_knownhost_check](https://linux.die.net/man/3/libssh2_knownhost_check)** (3)***

## Referenced By

**[libssh2_knownhost_addc](https://linux.die.net/man/3/libssh2_knownhost_addc)** (3), **[libssh2_knownhost_checkp](https://linux.die.net/man/3/libssh2_knownhost_checkp)** (3), **[libssh2_knownhost_del](https://linux.die.net/man/3/libssh2_knownhost_del)** (3), **[libssh2_knownhost_readfile](https://linux.die.net/man/3/libssh2_knownhost_readfile)** (3)