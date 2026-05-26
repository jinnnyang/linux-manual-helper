---
title: dh_get_ex_new_index(3) - Linux man page
source: "https://linux.die.net/man/3/dh_get_ex_new_index"
---

# dh_get_ex_new_index(3) - Linux man page

## Name

DH_get_ex_new_index, DH_set_ex_data, DH_get_ex_data - add application specific data to DH structures

## Synopsis

```
#include <openssl/dh.h>

int DH_get_ex_new_index(long argl, void *argp,
               CRYPTO_EX_new *new_func,
               CRYPTO_EX_dup *dup_func,
               CRYPTO_EX_free *free_func);

int DH_set_ex_data(DH *d, int idx, void *arg);

char *DH_get_ex_data(DH *d, int idx);
```

## Description

These functions handle application specific data in DH structures. Their usage is identical to that of *RSA_get_ex_new_index()* , *RSA_set_ex_data()* and *RSA_get_ex_data()* as described in **[rsa_get_ex_new_index](https://linux.die.net/man/3/rsa_get_ex_new_index)** (3).

## See Also

**[rsa_get_ex_new_index](https://linux.die.net/man/3/rsa_get_ex_new_index)** (3), **[dh](https://linux.die.net/man/3/dh)** (3)

## History

*DH_get_ex_new_index()* , *DH_set_ex_data()* and *DH_get_ex_data()* are available since OpenSSL 0.9.5.

## Referenced By

**[crypto_set_ex_data](https://linux.die.net/man/3/crypto_set_ex_data)** (3)