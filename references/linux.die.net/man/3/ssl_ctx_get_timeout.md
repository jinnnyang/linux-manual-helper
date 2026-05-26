---
title: ssl_ctx_get_timeout(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_ctx_get_timeout"
---

# ssl_ctx_get_timeout(3) - Linux man page

## Name

SSL_CTX_set_timeout, SSL_CTX_get_timeout - manipulate timeout values for session caching

## Synopsis

```
#include <openssl/ssl.h>

long SSL_CTX_set_timeout(SSL_CTX *ctx, long t);
long SSL_CTX_get_timeout(SSL_CTX *ctx);
```

## Description

*SSL_CTX_set_timeout()* sets the timeout for newly created sessions for **ctx** to **t** . The timeout value **t** must be given in seconds.

*SSL_CTX_get_timeout()* returns the currently set timeout value for **ctx** .

## Notes

Whenever a new session is created, it is assigned a maximum lifetime. This lifetime is specified by storing the creation time of the session and the timeout value valid at this time. If the actual time is later than creation time plus timeout, the session is not reused.

Due to this realization, all sessions behave according to the timeout value valid at the time of the session negotiation. Changes of the timeout value do not affect already established sessions.

The expiration time of a single session can be modified using the **[ssl_session_get_time](https://linux.die.net/man/3/ssl_session_get_time)** (3) family of functions.

Expired sessions are removed from the internal session cache, whenever **[ssl_ctx_flush_sessions](https://linux.die.net/man/3/ssl_ctx_flush_sessions)** (3) is called, either directly by the application or automatically (see **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3))

The default value for session timeout is decided on a per protocol basis, see **[ssl_get_default_timeout](https://linux.die.net/man/3/ssl_get_default_timeout)** (3). All currently supported protocols have the same default timeout value of 300 seconds.

## Return Values

*SSL_CTX_set_timeout()* returns the previously set timeout value.

*SSL_CTX_get_timeout()* returns the currently set timeout value.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3), **[ssl_session_get_time](https://linux.die.net/man/3/ssl_session_get_time)** (3), **[ssl_ctx_flush_sessions](https://linux.die.net/man/3/ssl_ctx_flush_sessions)** (3), **[ssl_get_default_timeout](https://linux.die.net/man/3/ssl_get_default_timeout)** (3)