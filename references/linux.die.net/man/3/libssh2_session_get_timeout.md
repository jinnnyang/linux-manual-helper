---
title: libssh2_session_get_timeout(3) - Linux man page
source: "https://linux.die.net/man/3/libssh2_session_get_timeout"
---

# libssh2_session_get_timeout(3) - Linux man page

## Name

libssh2_session_get_timeout - get the timeout for blocking functions

## Synopsis

#include <libssh2.h>

```
long libssh2_session_get_timeout(LIBSSH2_SESSION *session);
```

## Description

Returns the **timeout** (in milliseconds) for how long a blocking the libssh2 function calls may wait until they consider the situation an error and return LIBSSH2_ERROR_TIMEOUT.

By default libssh2 has no timeout (zero) for blocking functions.

## Return Value

The value of the timeout setting.

## Availability

Added in 1.2.9

## See Also

****[libssh2_session_set_timeout](https://linux.die.net/man/3/libssh2_session_set_timeout)** (3)**