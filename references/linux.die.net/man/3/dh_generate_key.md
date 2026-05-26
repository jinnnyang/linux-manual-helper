---
title: dh_generate_key(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/dh_generate_key"
---

# dh_generate_key(3) - Linux man page

## Name

DH_generate_key, DH_compute_key - perform Diffie-Hellman key exchange

## Synopsis

```
#include <openssl/dh.h>

int DH_generate_key(DH *dh);

int DH_compute_key(unsigned char *key, BIGNUM *pub_key, DH *dh);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEK4fCEnKByV2Xp4fEHpN7FM&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/0dba79443be04f109bd6fb2128ce4a7c-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaRDOBlVQ5bKM2eQX-_B2AjAYWrPmaBM6zjitd09D4Bt7yvGcbOkZpMFsmSQ6qZ5i8YG1XD-DREEpzaKYiTTGqycNeoCSA)

*DH_generate_key()* performs the first step of a Diffie-Hellman key exchange by generating private and public DH values. By calling *DH_compute_key()* , these are combined with the other party's public value to compute the shared key.

*DH_generate_key()* expects **dh** to contain the shared parameters **dh->p** and **dh->g** . It generates a random private DH value unless **dh->priv_key** is already set, and computes the corresponding public value **dh->pub_key** , which can then be published.

*DH_compute_key()* computes the shared secret from the private DH value in **dh** and the other party's public value in **pub_key** and stores it in **key** . **key** must point to **DH_size(dh)** bytes of memory.

## Return Values

*DH_generate_key()* returns 1 on success, 0 otherwise.

*DH_compute_key()* returns the size of the shared secret on success, -1 on error.

The error codes can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

## See Also

**[dh](https://linux.die.net/man/3/dh)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[rand](https://linux.die.net/man/3/rand)** (3), **[dh_size](https://linux.die.net/man/3/dh_size)** (3)

## History

*DH_generate_key()* and *DH_compute_key()* are available in all versions of SSLeay and OpenSSL.

## Referenced By

**[dh_new](https://linux.die.net/man/3/dh_new)** (3)