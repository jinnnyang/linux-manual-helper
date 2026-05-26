---
title: libssh2_knownhost_del(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_knownhost_del"
---

# libssh2_knownhost_del(3) - Linux man page

## Name

libssh2_knownhost_del - delete a known host entry

## Synopsis

#include <libssh2.h>

int libssh2_knownhost_del(LIBSSH2_KNOWNHOSTS *hosts, struct libssh2_knownhost *entry);

## Description

Delete a known host entry from the collection of known hosts.

*entry* is a pointer to a struct that you can extract with ***[libssh2_knownhost_check](https://linux.die.net/man/3/libssh2_knownhost_check)** (3)* or ***[libssh2_knownhost_get](https://linux.die.net/man/3/libssh2_knownhost_get)** (3)* .

## Return Value

Returns a regular libssh2 error code, where negative values are error codes and 0 indicates success.

## Availability

Added in libssh2 1.2

## See Also

*****[libssh2_knownhost_init](https://linux.die.net/man/3/libssh2_knownhost_init)** (3) **[libssh2_knownhost_free](https://linux.die.net/man/3/libssh2_knownhost_free)** (3) **[libssh2_knownhost_add](https://linux.die.net/man/3/libssh2_knownhost_add)** (3) **[libssh2_knownhost_check](https://linux.die.net/man/3/libssh2_knownhost_check)** (3)***