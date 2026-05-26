---
title: "d2i_x509_name(3): X509_NAME encoding functions - Linux man page"
source: "https://linux.die.net/man/3/d2i_x509_name"
---

# d2i_x509_name(3) - Linux man page

## Name

d2i_X509_NAME, i2d_X509_NAME - X509_NAME encoding functions

## Synopsis

```
#include <openssl/x509.h>

X509_NAME *d2i_X509_NAME(X509_NAME **a, unsigned char **pp, long length);
int i2d_X509_NAME(X509_NAME *a, unsigned char **pp);
```

## Description

These functions decode and encode an **X509_NAME** structure which is the the same as the **Name** type defined in RFC2459 (and elsewhere) and used for example in certificate subject and issuer names.

Othewise the functions behave in a similar way to *d2i_X509()* and *i2d_X509()* described in the **[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3) manual page.

## See Also

**[d2i_x509](https://linux.die.net/man/3/d2i_x509)** (3)

## History

TBA

## Referenced By

**[x509](https://linux.die.net/man/3/x509)** (3), **[x509_name_add_entry_by_nid](https://linux.die.net/man/3/x509_name_add_entry_by_nid)** (3), **[x509_name_entry_get_object](https://linux.die.net/man/3/x509_name_entry_get_object)** (3), **[x509_name_get_text_by_obj](https://linux.die.net/man/3/x509_name_get_text_by_obj)** (3)