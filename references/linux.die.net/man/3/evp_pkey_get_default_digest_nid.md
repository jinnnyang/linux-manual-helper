---
title: evp_pkey_get_default_digest_nid(3) - Linux man page
source: "https://linux.die.net/man/3/evp_pkey_get_default_digest_nid"
---

# evp_pkey_get_default_digest_nid(3) - Linux man page

## Name

EVP_PKEY_get_default_digest_nid - get default signature digest

## Synopsis

```
#include <openssl/evp.h>
int EVP_PKEY_get_default_digest_nid(EVP_PKEY *pkey, int *pnid);
```

## Description

The *EVP_PKEY_get_default_digest_nid()* function sets **pnid** to the default message digest NID for the public key signature operations associated with key **pkey** .

## Notes

For all current standard OpenSSL public key algorithms SHA1 is returned.

## Return Values

The *EVP_PKEY_get_default_digest_nid()* function returns 1 if the message digest is advisory (that is other digests can be used) and 2 if it is mandatory (other digests can not be used). It returns 0 or a negative value for failure. In particular a return value of -2 indicates the operation is not supported by the public key algorithm.

## See Also

**[evp_pkey_ctx_new](https://linux.die.net/man/3/evp_pkey_ctx_new)** (3), **[evp_pkey_sign](https://linux.die.net/man/3/evp_pkey_sign)** (3), **[evp_pkey_verify](https://linux.die.net/man/3/evp_pkey_verify)** (3), **[evp_pkey_verifyrecover](https://linux.die.net/man/3/evp_pkey_verifyrecover)** (3),

## History

This function was first added to OpenSSL 1.0.0.