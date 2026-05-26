---
title: pem_write_bio_pkcs7_stream(3) - Linux man page
source: "https://linux.die.net/man/3/pem_write_bio_pkcs7_stream"
---

# pem_write_bio_pkcs7_stream(3) - Linux man page

## Name

PEM_write_bio_PKCS7_stream - output PKCS7 structure in PEM format.

## Synopsis

```
#include <openssl/pkcs7.h>
#include <openssl/pem.h>

int PEM_write_bio_PKCS7_stream(BIO *out, PKCS7 *p7, BIO *data, int flags);
```

## Description

*PEM_write_bio_PKCS7_stream()* outputs a PKCS7 structure in PEM format.

It is otherwise identical to the function *SMIME_write_PKCS7()* .

## Notes

This function is effectively a version of the *PEM_write_bio_PKCS7()* supporting streaming.

## Return Values

*PEM_write_bio_PKCS7_stream()* returns 1 for success or 0 for failure.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[pkcs7_sign](https://linux.die.net/man/3/pkcs7_sign)** (3), **[pkcs7_verify](https://linux.die.net/man/3/pkcs7_verify)** (3), **[pkcs7_encrypt](https://linux.die.net/man/3/pkcs7_encrypt)** (3) **[pkcs7_decrypt](https://linux.die.net/man/3/pkcs7_decrypt)** (3), **[smime_write_pkcs7](https://linux.die.net/man/3/smime_write_pkcs7)** (3), **[i2d_pkcs7_bio_stream](https://linux.die.net/man/3/i2d_pkcs7_bio_stream)** (3)

## History

*PEM_write_bio_PKCS7_stream()* was added to OpenSSL 1.0.0