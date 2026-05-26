---
title: "dsa_do_verify(3): raw DSA signature operations - Linux man pagetemu"
source: "https://linux.die.net/man/3/dsa_do_verify"
---

# dsa_do_verify(3) - Linux man page

## Name

DSA_do_sign, DSA_do_verify - raw DSA signature operations

## Synopsis

```
#include <openssl/dsa.h>

DSA_SIG *DSA_do_sign(const unsigned char *dgst, int dlen, DSA *dsa);

int DSA_do_verify(const unsigned char *dgst, int dgst_len,
            DSA_SIG *sig, DSA *dsa);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEF5cN3MPa8f2DEUCx47vlKo&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRNvB4gD5oCbNL4HJHT4vxPYPLay3rdtfOgyktY01ZWHroOrvgaQG96sJuFR8N2ciy5Dlcvxo1G-7n4z2qVSAn1oPTEhQ)

*DSA_do_sign()* computes a digital signature on the **len** byte message digest **dgst** using the private key **dsa** and returns it in a newly allocated **DSA_SIG** structure.

**[dsa_sign_setup](https://linux.die.net/man/3/dsa_sign_setup)** (3) may be used to precompute part of the signing operation in case signature generation is time-critical.

*DSA_do_verify()* verifies that the signature **sig** matches a given message digest **dgst** of size **len** . **dsa** is the signer's public key.

## Return Values

*DSA_do_sign()* returns the signature, NULL on error. *DSA_do_verify()* returns 1 for a valid signature, 0 for an incorrect signature and -1 on error. The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[dsa](https://linux.die.net/man/3/dsa)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[dsa_sig_new](https://linux.die.net/man/3/dsa_sig_new)** (3), **[dsa_sign](https://linux.die.net/man/3/dsa_sign)** (3)

## History

*DSA_do_sign()* and *DSA_do_verify()* were added in OpenSSL 0.9.3.