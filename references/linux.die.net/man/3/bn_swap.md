---
title: "bn_swap(3): exchange BIGNUMs - Linux man page"
source: "https://linux.die.net/man/3/bn_swap"
---

# bn_swap(3) - Linux man page

## Name

BN_swap - exchange BIGNUMs

## Synopsis

```
#include <openssl/bn.h>

void BN_swap(BIGNUM *a, BIGNUM *b);
```

## Description

*BN_swap()* exchanges the values of *a* and *b* .

**[bn](https://linux.die.net/man/3/bn)** (3)

## History

BN_swap was added in OpenSSL 0.9.7.