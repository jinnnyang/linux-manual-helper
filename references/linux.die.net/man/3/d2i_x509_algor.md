---
title: d2i_x509_algor(3) - Linux man page
source: "https://linux.die.net/man/3/d2i_x509_algor"
---

# d2i_x509_algor(3) - Linux man page

## Name

d2i_X509_ALGOR, i2d_X509_ALGOR - AlgorithmIdentifier functions.

## Synopsis

```
#include <openssl/x509.h>

X509_ALGOR *d2i_X509_ALGOR(X509_ALGOR **a, unsigned char **pp, long length);
int i2d_X509_ALGOR(X509_ALGOR *a, unsigned char **pp);
```

## Description

These functions decode and encode an **X509_ALGOR** structure which is equivalent to the **AlgorithmIdentifier** structure.

Othewise these behave in a similar way to *d2i_X509()* and *i2d_X509()* described in the **[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3) manual page.

## See Also

**[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3)

## History

TBA

## Referenced By

**[x509](https://linux.die.net/man/3/x509)** (3)