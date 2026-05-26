---
title: d2i_x509_crl(3) - Linux man page
source: "https://linux.die.net/man/3/d2i_x509_crl"
---

# d2i_x509_crl(3) - Linux man page

## Name

d2i_X509_CRL, i2d_X509_CRL, d2i_X509_CRL_bio, d2i_509_CRL_fp, i2d_X509_CRL_bio, i2d_X509_CRL_fp - PKCS#10 certificate request functions.

## Synopsis

```
#include <openssl/x509.h>

X509_CRL *d2i_X509_CRL(X509_CRL **a, const unsigned char **pp, long length);
int i2d_X509_CRL(X509_CRL *a, unsigned char **pp);

X509_CRL *d2i_X509_CRL_bio(BIO *bp, X509_CRL **x);
X509_CRL *d2i_X509_CRL_fp(FILE *fp, X509_CRL **x);

int i2d_X509_CRL_bio(BIO *bp, X509_CRL *x);
int i2d_X509_CRL_fp(FILE *fp, X509_CRL *x);
```

## Description

These functions decode and encode an X509 CRL (certificate revocation list).

Othewise the functions behave in a similar way to *d2i_X509()* and *i2d_X509()* described in the **[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3) manual page.

## See Also

**[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3)

## History

TBA

## Referenced By

**[x509](https://linux.die.net/man/3/x509)** (3)