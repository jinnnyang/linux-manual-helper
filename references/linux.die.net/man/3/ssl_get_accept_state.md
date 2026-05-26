---
title: ssl_get_accept_state(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_get_accept_state"
---

# ssl_get_accept_state(3) - Linux man page

## Name

SSL_set_connect_state, SSL_get_accept_state - prepare SSL object to work in client or server mode

## Synopsis

```
#include <openssl/ssl.h>

void SSL_set_connect_state(SSL *ssl);

void SSL_set_accept_state(SSL *ssl);
```

## Description

*SSL_set_connect_state()* sets **ssl** to work in client mode.

*SSL_set_accept_state()* sets **ssl** to work in server mode.

## Notes

When the SSL_CTX object was created with **[ssl_ctx_new](https://linux.die.net/man/3/ssl_ctx_new)** (3), it was either assigned a dedicated client method, a dedicated server method, or a generic method, that can be used for both client and server connections. (The method might have been changed with **[ssl_ctx_set_ssl_version](https://linux.die.net/man/3/ssl_ctx_set_ssl_version)** (3) or *SSL_set_ssl_method()* .)

When beginning a new handshake, the SSL engine must know whether it must call the connect (client) or accept (server) routines. Even though it may be clear from the method chosen, whether client or server mode was requested, the handshake routines must be explicitly set.

When using the **[ssl_connect](https://linux.die.net/man/3/ssl_connect)** (3) or **[ssl_accept](https://linux.die.net/man/3/ssl_accept)** (3) routines, the correct handshake routines are automatically set. When performing a transparent negotiation using **[ssl_write](https://linux.die.net/man/3/ssl_write)** (3) or **[ssl_read](https://linux.die.net/man/3/ssl_read)** (3), the handshake routines must be explicitly set in advance using either *SSL_set_connect_state()* or *SSL_set_accept_state()* .

## Return Values

*SSL_set_connect_state()* and *SSL_set_accept_state()* do not return diagnostic information.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_new](https://linux.die.net/man/3/ssl_new)** (3), **[ssl_ctx_new](https://linux.die.net/man/3/ssl_ctx_new)** (3), **[ssl_connect](https://linux.die.net/man/3/ssl_connect)** (3), **[ssl_accept](https://linux.die.net/man/3/ssl_accept)** (3), **[ssl_write](https://linux.die.net/man/3/ssl_write)** (3), **[ssl_read](https://linux.die.net/man/3/ssl_read)** (3), **[ssl_do_handshake](https://linux.die.net/man/3/ssl_do_handshake)** (3), **[ssl_ctx_set_ssl_version](https://linux.die.net/man/3/ssl_ctx_set_ssl_version)** (3)