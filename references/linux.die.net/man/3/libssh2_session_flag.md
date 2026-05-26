---
title: "libssh2_session_flag(3): TODO - Linux man page"
source: "https://linux.die.net/man/3/libssh2_session_flag"
---

# libssh2_session_flag(3) - Linux man page

## Name

libssh2_session_flag - TODO

## Synopsis

int libssh2_session_flag(LIBSSH2_SESSION *session, int flag, int value);

## Description

Set options for the created session. *flag* is the option to set, while *value* is typically set to 1 or 0 to enable or disable the option.

## Flags

LIBSSH2_FLAG_SIGPIPE
: If set, libssh2 will not attempt to block SIGPIPEs but will let them trigger from the underlying socket layer.

LIBSSH2_FLAG_COMPRESS
: If set - before the connection negotiation is performed - libssh2 will try to negotiate compression enabling for this connection. By default libssh2 will not attempt to use compression.

## Return Value

Returns regular libssh2 error code.

## Availability

This function has existed since the age of dawn. LIBSSH2_FLAG_COMPRESS was added in version 1.2.8.

## See Also