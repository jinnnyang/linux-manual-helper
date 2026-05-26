---
title: libssh2_channel_write_stderr(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_channel_write_stderr"
---

# libssh2_channel_write_stderr(3) - Linux man page

## Name

libssh2_channel_write_stderr - convenience macro for ***[libssh2_channel_write_ex](https://linux.die.net/man/3/libssh2_channel_write_ex)** (3)*

## Synopsis

```
#include <libssh2.h>

ssize_t libssh2_channel_write_stderr(LIBSSH2_CHANNEL *channel, const char *buf, size_t buflen);
```

## Description

This is a macro defined in a public libssh2 header file that is using the underlying function ***[libssh2_channel_write_ex](https://linux.die.net/man/3/libssh2_channel_write_ex)** (3)* .

## Return Value

See ***[libssh2_channel_write_ex](https://linux.die.net/man/3/libssh2_channel_write_ex)** (3)*

## Errors

See ***[libssh2_channel_write_ex](https://linux.die.net/man/3/libssh2_channel_write_ex)** (3)*

## See Also

****[libssh2_channel_write_ex](https://linux.die.net/man/3/libssh2_channel_write_ex)** (3)**