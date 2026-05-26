---
title: "ssl_do_handshake(3): perform TLS/SSL handshake - Linux man page"
source: "https://linux.die.net/man/3/ssl_do_handshake"
---

# ssl_do_handshake(3) - Linux man page

## Name

SSL_do_handshake - perform a TLS/SSL handshake

## Synopsis

```
#include <openssl/ssl.h>

int SSL_do_handshake(SSL *ssl);
```

## Description

*SSL_do_handshake()* will wait for a SSL/TLS handshake to take place. If the connection is in client mode, the handshake will be started. The handshake routines may have to be explicitly set in advance using either **[ssl_set_connect_state](https://linux.die.net/man/3/ssl_set_connect_state)** (3) or **SSL_set_accept_state** (3).

## Notes

The behaviour of *SSL_do_handshake()* depends on the underlying BIO .

If the underlying BIO is **blocking** , *SSL_do_handshake()* will only return once the handshake has been finished or an error occurred, except for SGC (Server Gated Cryptography). For SGC , *SSL_do_handshake()* may return with -1, but *SSL_get_error()* will yield **SSL_ERROR_WANT_READ/WRITE** and *SSL_do_handshake()* should be called again.

If the underlying BIO is **non-blocking** , *SSL_do_handshake()* will also return when the underlying BIO could not satisfy the needs of *SSL_do_handshake()* to continue the handshake. In this case a call to *SSL_get_error()* with the return value of *SSL_do_handshake()* will yield **SSL_ERROR_WANT_READ** or **SSL_ERROR_WANT_WRITE** . The calling process then must repeat the call after taking appropriate action to satisfy the needs of *SSL_do_handshake()* . The action depends on the underlying BIO . When using a non-blocking socket, nothing is to be done, but *select()* can be used to check for the required condition. When using a buffering BIO , like a BIO pair, data must be written into or retrieved out of the BIO before being able to continue.

## Return Values

The following return values can occur:

1.

The TLS/SSL handshake was successfully completed, a TLS/SSL connection has been established.

2.

The TLS/SSL handshake was not successful but was shut down controlled and by the specifications of the TLS/SSL protocol. Call *SSL_get_error()* with the return value **ret** to find out the reason.

3.

<0
The TLS/SSL handshake was not successful because a fatal error occurred either at the protocol level or a connection failure occurred. The shutdown was not clean. It can also occur of action is need to continue the operation for non-blocking BIOs. Call *SSL_get_error()* with the return value **ret** to find out the reason.

## See Also

**[ssl_get_error](https://linux.die.net/man/3/ssl_get_error)** (3), **[ssl_connect](https://linux.die.net/man/3/ssl_connect)** (3), **[ssl_accept](https://linux.die.net/man/3/ssl_accept)** (3), **[ssl](https://linux.die.net/man/3/ssl)** (3), **[bio](https://linux.die.net/man/3/bio)** (3), **[ssl_set_connect_state](https://linux.die.net/man/3/ssl_set_connect_state)** (3)

## Pod Errors

Hey! **The above document had some coding errors, which are explained below:**

Around line 53:
: You have '=item 0' instead of the expected '=item 2'

Around line 59:
: Expected '=item 3'