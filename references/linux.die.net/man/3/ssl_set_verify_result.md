---
title: ssl_set_verify_result(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_set_verify_result"
---

# ssl_set_verify_result(3) - Linux man page

## Name

SSL_set_verify_result - override result of peer certificate verification

## Synopsis

```
#include <openssl/ssl.h>

void SSL_set_verify_result(SSL *ssl, long verify_result);
```

## Description

*SSL_set_verify_result()* sets **verify_result** of the object **ssl** to be the result of the verification of the X509 certificate presented by the peer, if any.

## Notes

*SSL_set_verify_result()* overrides the verification result. It only changes the verification result of the **ssl** object. It does not become part of the established session, so if the session is to be reused later, the original value will reappear.

The valid codes for **verify_result** are documented in **[verify](https://linux.die.net/man/1/verify)** (1).

## Return Values

*SSL_set_verify_result()* does not provide a return value.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_get_verify_result](https://linux.die.net/man/3/ssl_get_verify_result)** (3), **[ssl_get_peer_certificate](https://linux.die.net/man/3/ssl_get_peer_certificate)** (3), **[verify](https://linux.die.net/man/1/verify)** (1)