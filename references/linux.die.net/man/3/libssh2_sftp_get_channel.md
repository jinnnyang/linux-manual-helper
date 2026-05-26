---
title: libssh2_sftp_get_channel(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_sftp_get_channel"
---

# libssh2_sftp_get_channel(3) - Linux man page

## Name

libssh2_sftp_get_channel - return the channel of sftp

## Synopsis

```
#include <libssh2.h>
#include <libssh2_sftp.h>
```

LIBSSH2_CHANNEL *libssh2_sftp_get_channel(LIBSSH2_SFTP *sftp);

## Description

*sftp* - SFTP instance as returned by *****[libssh2_sftp_init](https://linux.die.net/man/3/libssh2_sftp_init)** (3)***  
Return the channel of the given sftp handle.

## Return Value

The channel of the SFTP instance or NULL if something was wrong.

## Availability

Added in 1.4.0

## See Also

*****[libssh2_sftp_init](https://linux.die.net/man/3/libssh2_sftp_init)** (3)***