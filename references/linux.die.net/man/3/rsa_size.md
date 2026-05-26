---
title: "rsa_size(3): RSA modulus size - Linux man page"
source: "https://linux.die.net/man/3/rsa_size"
---

# rsa_size(3) - Linux man page

## Name

RSA_size - get RSA modulus size

## Synopsis

```
#include <openssl/rsa.h>

int RSA_size(const RSA *rsa);
```

## Description

This function returns the RSA modulus size in bytes. It can be used to determine how much memory must be allocated for an RSA encrypted value.

**rsa->n** must not be **NULL** .

## Return Value

The size in bytes.

## See Also

**[rsa](https://linux.die.net/man/3/rsa)** (3)

## History

*RSA_size()* is available in all versions of SSLeay and OpenSSL.

## Referenced By

**[bn_num_bytes](https://linux.die.net/man/3/bn_num_bytes)** (3), **[rsa_public_encrypt](https://linux.die.net/man/3/rsa_public_encrypt)** (3)