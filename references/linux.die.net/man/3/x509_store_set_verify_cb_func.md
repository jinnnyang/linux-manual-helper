---
title: x509_store_set_verify_cb_func(3) - Linux man page
source: "https://linux.die.net/man/3/x509_store_set_verify_cb_func"
---

# x509_store_set_verify_cb_func(3) - Linux man page

## Name

X509_STORE_set_verify_cb_func, X509_STORE_set_verify_cb - set verification callback

## Synopsis

```
#include <openssl/x509_vfy.h>

void X509_STORE_set_verify_cb(X509_STORE *st,
                               int (*verify_cb)(int ok, X509_STORE_CTX *ctx));

void X509_STORE_set_verify_cb_func(X509_STORE *st,
                               int (*verify_cb)(int ok, X509_STORE_CTX *ctx));
```

## Description

*X509_STORE_set_verify_cb()* sets the verification callback of **ctx** to **verify_cb** overwriting any existing callback.

*X509_STORE_set_verify_cb_func()* also sets the verification callback but it is implemented as a macro.

## Notes

The verification callback from an **X509_STORE** is inherited by the corresponding **X509_STORE_CTX** structure when it is initialized. This can be used to set the verification callback when the **X509_STORE_CTX** is otherwise inaccessible (for example during S/MIME verification).

## Bugs

The macro version of this function was the only one available before OpenSSL 1.0.0.

## Return Values

*X509_STORE_set_verify_cb()* and *X509_STORE_set_verify_cb_func()* do not return a value.

## See Also

**[x509_store_ctx_set_verify_cb](https://linux.die.net/man/3/x509_store_ctx_set_verify_cb)** (3) **[cms_verify](https://linux.die.net/man/3/cms_verify)** (3)

## History

*X509_STORE_set_verify_cb_func()* is available in all versions of SSLeay and OpenSSL.

*X509_STORE_set_verify_cb()* was added to OpenSSL 1.0.0.