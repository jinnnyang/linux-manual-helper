---
title: "ssl_get_rbio(3): BIO linked to SSL object - Linux man page"
source: "https://linux.die.net/man/3/ssl_get_rbio"
---

# ssl_get_rbio(3) - Linux man page

## Name

SSL_get_rbio - get BIO linked to an SSL object

## Synopsis

```
#include <openssl/ssl.h>

BIO *SSL_get_rbio(SSL *ssl);
BIO *SSL_get_wbio(SSL *ssl);
```

## Description

*SSL_get_rbio()* and *SSL_get_wbio()* return pointers to the BIOs for the read or the write channel, which can be different. The reference count of the BIO is not incremented.

## Return Values

The following return values can occur:

NULL
: No BIO was connected to the SSL object

Any other pointer
: The BIO linked to **ssl** .

## See Also

**[ssl_set_bio](https://linux.die.net/man/3/ssl_set_bio)** (3), **[ssl](https://linux.die.net/man/3/ssl)** (3) , **[bio](https://linux.die.net/man/3/bio)** (3)