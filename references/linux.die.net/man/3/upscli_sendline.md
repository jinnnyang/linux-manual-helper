---
title: "upscli_sendline(3): send single command to UPS - Linux man page"
source: "https://linux.die.net/man/3/upscli_sendline"
---

# upscli_sendline(3) - Linux man page

## Name

upscli_sendline - send a single command to a UPS

## Synopsis

```
#include <upsclient.h>

int upscli_sendline(UPSCONN_t *ups, const char *buf, size_t buflen);
```

## Description

The **upscli_sendline()** function takes the pointer *ups* to a UPSCONN_t state structure and transmits a buffer *buf* of size *buflen* to the server.

The data in *buf* must be a fully formatted protocol command as no parsing of the buffer occurs within this function.

## Return Value

The **upscli_sendline()** function returns 0 on success, or -1 if an error occurs.

## See Also

**[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_get](https://linux.die.net/man/3/upscli_get)** (3), **[upscli_readline](https://linux.die.net/man/3/upscli_readline)** (3), **upscli_sendline** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upscli_list_start](https://linux.die.net/man/3/upscli_list_start)** (3), **[upscli_splitaddr](https://linux.die.net/man/3/upscli_splitaddr)** (3), **[upscli_splitname](https://linux.die.net/man/3/upscli_splitname)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)