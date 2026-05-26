---
title: "rsa_sign_asn1_octet_string(3): RSA signatures - Linux man page"
source: "https://linux.die.net/man/3/rsa_sign_asn1_octet_string"
---

# rsa_sign_asn1_octet_string(3) - Linux man page

## Name

RSA_sign_ASN1_OCTET_STRING, RSA_verify_ASN1_OCTET_STRING - RSA signatures

## Synopsis

```
#include <openssl/rsa.h>

int RSA_sign_ASN1_OCTET_STRING(int dummy, unsigned char *m,
   unsigned int m_len, unsigned char *sigret, unsigned int *siglen,
   RSA *rsa);

int RSA_verify_ASN1_OCTET_STRING(int dummy, unsigned char *m,
   unsigned int m_len, unsigned char *sigbuf, unsigned int siglen,
   RSA *rsa);
```

## Description

*RSA_sign_ASN1_OCTET_STRING()* signs the octet string **m** of size **m_len** using the private key **rsa** represented in DER using PKCS #1 padding. It stores the signature in **sigret** and the signature size in **siglen** . **sigret** must point to **RSA_size(rsa)** bytes of memory.

**dummy** is ignored.

The random number generator must be seeded prior to calling *RSA_sign_ASN1_OCTET_STRING()* .

*RSA_verify_ASN1_OCTET_STRING()* verifies that the signature **sigbuf** of size **siglen** is the DER representation of a given octet string **m** of size **m_len** . **dummy** is ignored. **rsa** is the signer's public key.

## Return Values

*RSA_sign_ASN1_OCTET_STRING()* returns 1 on success, 0 otherwise. *RSA_verify_ASN1_OCTET_STRING()* returns 1 on successful verification, 0 otherwise.

The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## Bugs

These functions serve no recognizable purpose.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **objects** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[rsa](https://linux.die.net/man/3/rsa)** (3), **[rsa_sign](https://linux.die.net/man/3/rsa_sign)** (3), **[rsa_verify](https://linux.die.net/man/3/rsa_verify)** (3)

## History

*RSA_sign_ASN1_OCTET_STRING()* and *RSA_verify_ASN1_OCTET_STRING()* were added in SSLeay 0.8.