---
title: ssl_ctx_sessions(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_ctx_sessions"
---

# ssl_ctx_sessions(3) - Linux man page

## Name

SSL_CTX_sessions - access internal session cache

## Synopsis

```
#include <openssl/ssl.h>

struct lhash_st *SSL_CTX_sessions(SSL_CTX *ctx);
```

## Description

*SSL_CTX_sessions()* returns a pointer to the lhash databases containing the internal session cache for **ctx** .

## Notes

The sessions in the internal session cache are kept in an **[lhash](https://linux.die.net/man/3/lhash)** (3) type database. It is possible to directly access this database e.g. for searching. In parallel, the sessions form a linked list which is maintained separately from the **[lhash](https://linux.die.net/man/3/lhash)** (3) operations, so that the database must not be modified directly but by using the **[ssl_ctx_add_session](https://linux.die.net/man/3/ssl_ctx_add_session)** (3) family of functions.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[lhash](https://linux.die.net/man/3/lhash)** (3), **[ssl_ctx_add_session](https://linux.die.net/man/3/ssl_ctx_add_session)** (3), **[ssl_ctx_set_session_cache_mode](https://linux.die.net/man/3/ssl_ctx_set_session_cache_mode)** (3)