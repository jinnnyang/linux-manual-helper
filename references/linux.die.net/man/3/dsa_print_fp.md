---
title: "dsa_print_fp(3): print cryptographic parameters - Linux man page"
source: "https://linux.die.net/man/3/dsa_print_fp"
---

# dsa_print_fp(3) - Linux man page

## Name

RSA_print, RSA_print_fp, DSAparams_print, DSAparams_print_fp, DSA_print, DSA_print_fp, DHparams_print, DHparams_print_fp - print cryptographic parameters

## Synopsis

```
#include <openssl/rsa.h>

int RSA_print(BIO *bp, RSA *x, int offset);
int RSA_print_fp(FILE *fp, RSA *x, int offset);

#include <openssl/dsa.h>

int DSAparams_print(BIO *bp, DSA *x);
int DSAparams_print_fp(FILE *fp, DSA *x);
int DSA_print(BIO *bp, DSA *x, int offset);
int DSA_print_fp(FILE *fp, DSA *x, int offset);

#include <openssl/dh.h>

int DHparams_print(BIO *bp, DH *x);
int DHparams_print_fp(FILE *fp, DH *x);
```

## Description

A human-readable hexadecimal output of the components of the RSA key, DSA parameters or key or DH parameters is printed to **bp** or **fp** .

The output lines are indented by **offset** spaces.

## Return Values

These functions return 1 on success, 0 on error.

## See Also

**[dh](https://linux.die.net/man/3/dh)** (3), **[dsa](https://linux.die.net/man/3/dsa)** (3), **[rsa](https://linux.die.net/man/3/rsa)** (3), **[bn_bn2bin](https://linux.die.net/man/3/bn_bn2bin)** (3)

## History

*RSA_print()* , *RSA_print_fp()* , *DSA_print()* , *DSA_print_fp()* , *DH_print()* , *DH_print_fp()* are available in all versions of SSLeay and OpenSSL. *DSAparams_print()* and *DSAparams_print_fp()* were added in SSLeay 0.8.