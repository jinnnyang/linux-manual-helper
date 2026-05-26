---
title: ssl_ctx_get_verify_callback(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_ctx_get_verify_callback"
---

# ssl_ctx_get_verify_callback(3) - Linux man page

## Name

SSL_CTX_get_verify_mode, SSL_get_verify_mode, SSL_CTX_get_verify_depth, SSL_get_verify_depth, SSL_get_verify_callback, SSL_CTX_get_verify_callback - get currently set verification parameters

## Synopsis

```
#include <openssl/ssl.h>

int SSL_CTX_get_verify_mode(const SSL_CTX *ctx);
int SSL_get_verify_mode(const SSL *ssl);
int SSL_CTX_get_verify_depth(const SSL_CTX *ctx);
int SSL_get_verify_depth(const SSL *ssl);
int (*SSL_CTX_get_verify_callback(const SSL_CTX *ctx))(int, X509_STORE_CTX *);
int (*SSL_get_verify_callback(const SSL *ssl))(int, X509_STORE_CTX *);
```

## Description

*SSL_CTX_get_verify_mode()* returns the verification mode currently set in **ctx** .

*SSL_get_verify_mode()* returns the verification mode currently set in **ssl** .

*SSL_CTX_get_verify_depth()* returns the verification depth limit currently set in **ctx** . If no limit has been explicitly set, -1 is returned and the default value will be used.

*SSL_get_verify_depth()* returns the verification depth limit currently set in **ssl** . If no limit has been explicitly set, -1 is returned and the default value will be used.

*SSL_CTX_get_verify_callback()* returns a function pointer to the verification callback currently set in **ctx** . If no callback was explicitly set, the NULL pointer is returned and the default callback will be used.

*SSL_get_verify_callback()* returns a function pointer to the verification callback currently set in **ssl** . If no callback was explicitly set, the NULL pointer is returned and the default callback will be used.

## Return Values

See DESCRIPTION

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_verify](https://linux.die.net/man/3/ssl_ctx_set_verify)** (3)