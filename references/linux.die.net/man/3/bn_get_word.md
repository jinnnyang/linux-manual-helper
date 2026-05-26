---
title: "bn_get_word(3): BIGNUM assignment operations - Linux man pagetemu"
source: "https://linux.die.net/man/3/bn_get_word"
---

# bn_get_word(3) - Linux man page

## Name

BN_zero, BN_one, BN_value_one, BN_set_word, BN_get_word - BIGNUM assignment operations

## Synopsis

```
#include <openssl/bn.h>

int BN_zero(BIGNUM *a);
int BN_one(BIGNUM *a);

const BIGNUM *BN_value_one(void);

int BN_set_word(BIGNUM *a, unsigned long w);
unsigned long BN_get_word(BIGNUM *a);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKWJvFDirkgPswtCnmuF76A&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/182de8ad-9a84-4667-b31b-326063c902d3.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSj_krv7Fb0Y2tErpMQjmAGzFw2ytxWrTVyyuFOkdkQhOmt3A7FqI2Gp3l7AfjHikTrvvAergVr6CpYea1IKdaeWWP6Dw)

*BN_zero()* , *BN_one()* and *BN_set_word()* set **a** to the values 0, 1 and **w** respectively. *BN_zero()* and *BN_one()* are macros.

*BN_value_one()* returns a **BIGNUM** constant of value 1. This constant is useful for use in comparisons and assignment.

*BN_get_word()* returns **a** , if it can be represented as an unsigned long.

## Return Values

*BN_get_word()* returns the value **a** , and 0xffffffffL if **a** cannot be represented as an unsigned long.

*BN_zero()* , *BN_one()* and *BN_set_word()* return 1 on success, 0 otherwise. *BN_value_one()* returns the constant.

## Bugs

Someone might change the constant.

If a **BIGNUM** is equal to 0xffffffffL it can be represented as an unsigned long but this value is also returned on error.

## See Also

**[bn](https://linux.die.net/man/3/bn)** (3), **[bn_bn2bin](https://linux.die.net/man/3/bn_bn2bin)** (3)

## History

*BN_zero()* , *BN_one()* and *BN_set_word()* are available in all versions of SSLeay and OpenSSL. *BN_value_one()* and *BN_get_word()* were added in SSLeay 0.8.

*BN_value_one()* was changed to return a true const BIGNUM * in OpenSSL 0.9.7.