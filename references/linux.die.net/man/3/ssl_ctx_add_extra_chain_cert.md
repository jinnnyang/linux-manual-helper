---
title: ssl_ctx_add_extra_chain_cert(3) - Linux man page
source: "https://linux.die.net/man/3/ssl_ctx_add_extra_chain_cert"
---

# ssl_ctx_add_extra_chain_cert(3) - Linux man page

## Name

SSL_CTX_add_extra_chain_cert - add certificate to chain

## Synopsis

```
#include <openssl/ssl.h>

long SSL_CTX_add_extra_chain_cert(SSL_CTX ctx, X509 *x509)
```

## Description

*SSL_CTX_add_extra_chain_cert()* adds the certificate **x509** to the certificate chain presented together with the certificate. Several certificates can be added one after the other.

## Notes

When constructing the certificate chain, the chain will be formed from these certificates explicitly specified. If no chain is specified, the library will try to complete the chain from the available CA certificates in the trusted CA storage, see **[ssl_ctx_load_verify_locations](https://linux.die.net/man/3/ssl_ctx_load_verify_locations)** (3).

## Return Values

*SSL_CTX_add_extra_chain_cert()* returns 1 on success. Check out the error stack to find out the reason for failure otherwise.

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_use_certificate](https://linux.die.net/man/3/ssl_ctx_use_certificate)** (3), **[ssl_ctx_set_client_cert_cb](https://linux.die.net/man/3/ssl_ctx_set_client_cert_cb)** (3), **[ssl_ctx_load_verify_locations](https://linux.die.net/man/3/ssl_ctx_load_verify_locations)** (3)