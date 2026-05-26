---
title: ssl_ctx_flush_sessions(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_ctx_flush_sessions"
---

# ssl_ctx_flush_sessions(3) - Linux man page

## Name

SSL_CTX_flush_sessions, SSL_flush_sessions - remove expired sessions

## Synopsis

```
#include <openssl/ssl.h>

void SSL_CTX_flush_sessions(SSL_CTX *ctx, long tm);
void SSL_flush_sessions(SSL_CTX *ctx, long tm);
```

## Description

*SSL_CTX_flush_sessions()* causes a run through the session cache of **ctx** to remove sessions expired at time **tm** .

*SSL_flush_sessions()* is a synonym for *SSL_CTX_flush_sessions()* .

## Notes

If enabled, the internal session cache will collect all sessions established up to the specified maximum number (see *SSL_CTX_sess_set_cache_size()* ). As sessions will not be reused ones they are expired, they should be removed from the cache to save resources. This can either be done automatically whenever 255 new sessions were established (see **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3)) or manually by calling *SSL_CTX_flush_sessions()* .

The parameter **tm** specifies the time which should be used for the expiration test, in most cases the actual time given by **time** (0) will be used.

*SSL_CTX_flush_sessions()* will only check sessions stored in the internal cache. When a session is found and removed, the remove_session_cb is however called to synchronize with the external cache (see **[ssl_ctx_sess_set_get_cb](https://linux.die.net/man/3/ssl_ctx_sess_set_get_cb)** (3)).

## Return Values

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3), **[ssl_ctx_set_timeout](https://linux.die.net/man/3/ssl_ctx_set_timeout)** (3), **[ssl_ctx_sess_set_get_cb](https://linux.die.net/man/3/ssl_ctx_sess_set_get_cb)** (3)

## Referenced By

**[ssl_ctx_sess_set_cache_size](https://linux.die.net/man/3/ssl_ctx_sess_set_cache_size)** (3), **[ssl_get_default_timeout](https://linux.die.net/man/3/ssl_get_default_timeout)** (3), **[ssl_get_session](https://linux.die.net/man/3/ssl_get_session)** (3), **[ssl_session_free](https://linux.die.net/man/3/ssl_session_free)** (3)