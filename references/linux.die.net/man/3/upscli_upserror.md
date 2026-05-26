---
title: upscli_upserror(3) - Linux man page
source: "https://linux.die.net/man/3/upscli_upserror"
---

# upscli_upserror(3) - Linux man page

## Name

upscli_upserror - Get current error number for connection

## Synopsis

```
#include <upsclient.h>

int upscli_upserror(UPSCONN_t *ups);
```

## Description

The **upscli_upserror** () function takes the pointer *ups* to a UPSCONN_t state structure and returns the value of the internal error number, if any.

This is typically used to check for certain error values like UPSCLI_ERR_UNKCOMMAND. That specific error can be used for detecting older versions of **[upsd](https://linux.die.net/man/8/upsd)** (8) which might not support a given command.

Some error messages have additional meanings, so you should use **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3) to obtain readable error messages.

## Return Value

The **upscli_upserror** () function returns one of the UPSCLI_ERR_* values from upsclient.h, or 0 if no error has occurred.

## See Also

**[upscli_readline](https://linux.die.net/man/3/upscli_readline)** (3), **[upscli_sendline](https://linux.die.net/man/3/upscli_sendline)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3)

## Referenced By

**[upscli_connect](https://linux.die.net/man/3/upscli_connect)** (3), **[upscli_disconnect](https://linux.die.net/man/3/upscli_disconnect)** (3), **[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_get](https://linux.die.net/man/3/upscli_get)** (3), **[upscli_list_next](https://linux.die.net/man/3/upscli_list_next)** (3), **[upscli_list_start](https://linux.die.net/man/3/upscli_list_start)** (3), **[upscli_splitaddr](https://linux.die.net/man/3/upscli_splitaddr)** (3), **[upscli_splitname](https://linux.die.net/man/3/upscli_splitname)** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)