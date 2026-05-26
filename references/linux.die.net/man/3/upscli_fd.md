---
title: "upscli_fd(3): file descriptor for connection - Linux man page"
source: "https://linux.die.net/man/3/upscli_fd"
---

# upscli_fd(3) - Linux man page

## Name

upscli_fd - Get file descriptor for connection

## Synopsis

```
#include <upsclient.h>

int upscli_fd(UPSCONN_t *ups);
```

## Description

The **upscli_fd()** function takes the pointer *ups* to a UPSCONN_t state structure and returns the value of the file descriptor for that connection, if any.

This may be useful for determining if the connection to **[upsd](https://linux.die.net/man/8/upsd)** (8) has been lost.

## Return Value

The **upscli_fd()** function returns the file descriptor, which may be any non-negative number. It returns -1 if an error occurs.

## See Also

**[upscli_connect](https://linux.die.net/man/3/upscli_connect)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upscli_disconnect](https://linux.die.net/man/3/upscli_disconnect)** (3), **[upscli_list_start](https://linux.die.net/man/3/upscli_list_start)** (3), **[upscli_readline](https://linux.die.net/man/3/upscli_readline)** (3), **[upscli_sendline](https://linux.die.net/man/3/upscli_sendline)** (3), **[upscli_splitaddr](https://linux.die.net/man/3/upscli_splitaddr)** (3), **[upscli_splitname](https://linux.die.net/man/3/upscli_splitname)** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)