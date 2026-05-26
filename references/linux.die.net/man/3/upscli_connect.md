---
title: "upscli_connect(3): Open connection to NUT upsd - Linux man page"
source: "https://linux.die.net/man/3/upscli_connect"
---

# upscli_connect(3) - Linux man page

## Name

upscli_connect - Open a connection to a NUT upsd

## Synopsis

```
#include <upsclient.h>

int upscli_connect(UPSCONN_t *ups, const char *host, int port, int flags);
```

## Description

The **upscli_connect()** function takes the pointer *ups* to a UPSCONN_t state structure and opens a TCP connection to the *host* on the given *port* .

*flags* may be either UPSCLI_CONN_TRYSSL to try a SSL connection, or UPSCLI_CONN_REQSSL to require a SSL connection.

If SSL mode is required, this function will only return successfully if it is able to establish a SSL connection with the server. Possible reasons for failure include no SSL support on the server, and if **upsclient** itself hasn't been compiled with SSL support.

You must call **[upscli_disconnect](https://linux.die.net/man/3/upscli_disconnect)** (3) when finished with a connection, or your program will slowly leak memory and file descriptors.

## Return Value

The **upscli_connect()** function modifies the UPSCONN_t structure and returns 0 on success, or -1 if an error occurs.

## See Also

**[upscli_disconnect](https://linux.die.net/man/3/upscli_disconnect)** (3), **[upscli_fd](https://linux.die.net/man/3/upscli_fd)** (3), **[upscli_splitaddr](https://linux.die.net/man/3/upscli_splitaddr)** (3), **[upscli_splitname](https://linux.die.net/man/3/upscli_splitname)** (3), **[upscli_ssl](https://linux.die.net/man/3/upscli_ssl)** (3), **[upscli_strerror](https://linux.die.net/man/3/upscli_strerror)** (3), **[upscli_upserror](https://linux.die.net/man/3/upscli_upserror)** (3)

## Referenced By

**[upsclient](https://linux.die.net/man/3/upsclient)** (3)