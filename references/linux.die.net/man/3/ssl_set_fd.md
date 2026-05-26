---
title: ssl_set_fd(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_set_fd"
---

# ssl_set_fd(3) - Linux man page

## Name

SSL_set_fd - connect the SSL object with a file descriptor

## Synopsis

```
#include <openssl/ssl.h>

int SSL_set_fd(SSL *ssl, int fd);
int SSL_set_rfd(SSL *ssl, int fd);
int SSL_set_wfd(SSL *ssl, int fd);
```

## Description

*SSL_set_fd()* sets the file descriptor **fd** as the input/output facility for the TLS/SSL (encrypted) side of **ssl** . **fd** will typically be the socket file descriptor of a network connection.

When performing the operation, a **socket BIO** is automatically created to interface between the **ssl** and **fd** . The BIO and hence the SSL engine inherit the behaviour of **fd** . If **fd** is non-blocking, the **ssl** will also have non-blocking behaviour.

If there was already a BIO connected to **ssl** , *BIO_free()* will be called (for both the reading and writing side, if different).

*SSL_set_rfd()* and *SSL_set_wfd()* perform the respective action, but only for the read channel or the write channel, which can be set independently.

## Return Values

The following return values can occur:

0

The operation failed. Check the error stack to find out why.

1

The operation succeeded.

## See Also

**[ssl_get_fd](https://linux.die.net/man/3/ssl_get_fd)** (3), **[ssl_set_bio](https://linux.die.net/man/3/ssl_set_bio)** (3), **[ssl_connect](https://linux.die.net/man/3/ssl_connect)** (3), **[ssl_accept](https://linux.die.net/man/3/ssl_accept)** (3), **[ssl_shutdown](https://linux.die.net/man/3/ssl_shutdown)** (3), **[ssl](https://linux.die.net/man/3/ssl)** (3) , **[bio](https://linux.die.net/man/3/bio)** (3)