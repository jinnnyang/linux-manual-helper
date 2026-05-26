---
title: upscli_disconnect(3) - Linux man page
source: "https://linux.die.net/man/3/upscli_disconnect"
---

# upscli_disconnect(3) - Linux man page

## Name

upscli_disconnect - disconnect from a UPS server

## Synopsis

```
#include <upsclient.h>

int upscli_disconnect(UPSCONN_t *ups);
```

## Description

The **upscli_disconnect()** function takes the pointer *ups* to a UPSCONN_t state structure, shuts down the connection to the server, and frees dynamic memory used by the state structure. The UPSCONN_t structure is no longer valid after this function is called.

This function must be called, or your program will leak memory and file descriptors.

## Return Value

The **upscli_disconnect()** function returns 0 on success, or -1 if an error occurs.

## See Also

**[upscli_connect](https://linux.die.net/man/3/upscli_connect)** (3), **[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upscli_get](https://linux.die.net/man/3/upscli_get)** (3), **[upsclient](https://linux.die.net/man/3/upsclient)** (3)