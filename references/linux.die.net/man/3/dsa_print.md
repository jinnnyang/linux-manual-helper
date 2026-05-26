---
title: "dsa_print(3): print cryptographic parameters - Linux man pagetemu"
source: "https://linux.die.net/man/3/dsa_print"
---

# dsa_print(3) - Linux man page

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

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESENsF9Jxs1yC7xLEYTpNahtU&pixel=true) ![https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0feffb95a4384c599a1484f753eaf00f-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/875a47d7-7ac5-4aad-89d6-c6bc3af112d9.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSG7Ec4eRPVXRGGbqKwHphI-4SdBqqPhILFjUst3d4BGJnFUleOfc0sy0Dmvj3lOwY0qTgy6gZTl94bmSzo7lZAg0_Wow)