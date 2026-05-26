---
title: "ssl_get_client_ca_list(3): list of client CAs - Linux man page"
source: "https://linux.die.net/man/3/ssl_get_client_ca_list"
---

# ssl_get_client_ca_list(3) - Linux man page

## Name

SSL_get_client_CA_list, SSL_CTX_get_client_CA_list - get list of client CAs

## Synopsis

```
#include <openssl/ssl.h>

STACK_OF(X509_NAME) *SSL_get_client_CA_list(const SSL *s);
STACK_OF(X509_NAME) *SSL_CTX_get_client_CA_list(const SSL_CTX *ctx);
```

## Description

*SSL_CTX_get_client_CA_list()* returns the list of client CAs explicitly set for **ctx** using **[ssl_ctx_set_client_ca_list](https://linux.die.net/man/3/ssl_ctx_set_client_ca_list)** (3).

*SSL_get_client_CA_list()* returns the list of client CAs explicitly set for **ssl** using *SSL_set_client_CA_list()* or **ssl** 's SSL_CTX object with **[ssl_ctx_set_client_ca_list](https://linux.die.net/man/3/ssl_ctx_set_client_ca_list)** (3), when in server mode. In client mode, SSL_get_client_CA_list returns the list of client CAs sent from the server, if any.

## Return Values

*SSL_CTX_set_client_CA_list()* and *SSL_set_client_CA_list()* do not return diagnostic information.

*SSL_CTX_add_client_CA()* and *SSL_add_client_CA()* have the following return values:

STACK_OF (X509_NAMES)
: List of CA names explicitly set (for **ctx** or in server mode) or send by the server (client mode).

NULL
: No client CA list was explicitly set (for **ctx** or in server mode) or the server did not send a list of CAs (client mode).

## See Also

**[ssl](https://linux.die.net/man/3/ssl)** (3), **[ssl_ctx_set_client_ca_list](https://linux.die.net/man/3/ssl_ctx_set_client_ca_list)** (3), **[ssl_ctx_set_client_cert_cb](https://linux.die.net/man/3/ssl_ctx_set_client_cert_cb)** (3)

## Referenced By

**[ssl_ctx_load_verify_locations](https://linux.die.net/man/3/ssl_ctx_load_verify_locations)** (3)