---
title: ssl_get_default_timeout(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_get_default_timeout"
---

# ssl_get_default_timeout(3) - Linux man page

## Name

SSL_get_default_timeout - get default session timeout value

## Synopsis

```
#include <openssl/ssl.h>

long SSL_get_default_timeout(const SSL *ssl);
```

## Description

*SSL_get_default_timeout()* returns the default timeout value assigned to SSL_SESSION objects negotiated for the protocol valid for **ssl** .

## Notes

Whenever a new session is negotiated, it is assigned a timeout value, after which it will not be accepted for session reuse. If the timeout value was not explicitly set using **[ssl_ctx_set_timeout](https://linux.die.net/man/3/ssl_ctx_set_timeout)** (3), the hardcoded default timeout for the protocol will be used.

*SSL_get_default_timeout()* return this hardcoded value, which is 300 seconds for all currently supported protocols (SSLv2, SSLv3, and TLSv1).

## Return Values

See description.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3), **[ssl_session_get_time](https://linux.die.net/man/3/ssl_session_get_time)** (3), **[ssl_ctx_flush_sessions](https://linux.die.net/man/3/ssl_ctx_flush_sessions)** (3), **SSL_get_default_timeout** (3)