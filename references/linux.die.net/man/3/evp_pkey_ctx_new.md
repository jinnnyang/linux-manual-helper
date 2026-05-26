---
title: evp_pkey_ctx_new(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/evp_pkey_ctx_new"
---

# evp_pkey_ctx_new(3) - Linux man page

## Name

EVP_PKEY_CTX_new, EVP_PKEY_CTX_new_id, EVP_PKEY_CTX_dup, EVP_PKEY_CTX_free - public key algorithm context functions.

## Synopsis

```
#include <openssl/evp.h>

EVP_PKEY_CTX *EVP_PKEY_CTX_new(EVP_PKEY *pkey, ENGINE *e);
EVP_PKEY_CTX *EVP_PKEY_CTX_new_id(int id, ENGINE *e);
EVP_PKEY_CTX *EVP_PKEY_CTX_dup(EVP_PKEY_CTX *ctx);
void EVP_PKEY_CTX_free(EVP_PKEY_CTX *ctx);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDolBEIG4-oDV-i0J50IQAw&pixel=true) ![https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/61c5d3d98b674b10855179abf6ae0b97-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/637900a2/344274e5-4d39-49f6-b504-eaa2ecb6522d/d7d70d31da89d31caf9e99a2c81bd7ed.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSn1_Xx5qkJ_flbddB9IrPekqMAIjkTFQHK-QBiilJGqb-cmUP5lUFbO7jfg7ruNsU6jBh34kG-tx3BC1Jlli0bNP_KYg)

The *EVP_PKEY_CTX_new()* function allocates public key algorithm context using the algorithm specified in **pkey** and ENGINE **e** .

The *EVP_PKEY_CTX_new_id()* function allocates public key algorithm context using the algorithm specified by **id** and ENGINE **e** . It is normally used when no **EVP_PKEY** structure is associated with the operations, for example during parameter generation of key genration for some algorithms.

*EVP_PKEY_CTX_dup()* duplicates the context **ctx** .

*EVP_PKEY_CTX_free()* frees up the context **ctx** .

## Notes

The **EVP_PKEY_CTX** structure is an opaque public key algorithm context used by the OpenSSL high level public key API . Contexts **MUST NOT** be shared between threads: that is it is not permissible to use the same context simultaneously in two threads.

## Return Values

*EVP_PKEY_CTX_new()* , *EVP_PKEY_CTX_new_id()* , *EVP_PKEY_CTX_dup()* returns either the newly allocated **EVP_PKEY_CTX** structure of **NULL** if an error occurred.

*EVP_PKEY_CTX_free()* does not return a value.

## See Also

**[evp_pkey_new](https://linux.die.net/man/3/evp_pkey_new)** (3)

## History

These functions were first added to OpenSSL 1.0.0.

## Referenced By

**[evp_pkey_ctx_ctrl](https://linux.die.net/man/3/evp_pkey_ctx_ctrl)** (3), **[evp_pkey_decrypt](https://linux.die.net/man/3/evp_pkey_decrypt)** (3), **[evp_pkey_derive](https://linux.die.net/man/3/evp_pkey_derive)** (3), **[evp_pkey_encrypt](https://linux.die.net/man/3/evp_pkey_encrypt)** (3), **[evp_pkey_get_default_digest_nid](https://linux.die.net/man/3/evp_pkey_get_default_digest_nid)** (3), **[evp_pkey_keygen](https://linux.die.net/man/3/evp_pkey_keygen)** (3), **[evp_pkey_missing_parameters](https://linux.die.net/man/3/evp_pkey_missing_parameters)** (3), **[evp_pkey_print_public](https://linux.die.net/man/3/evp_pkey_print_public)** (3), **[evp_pkey_sign](https://linux.die.net/man/3/evp_pkey_sign)** (3), **[evp_pkey_verify](https://linux.die.net/man/3/evp_pkey_verify)** (3), **[evp_pkey_verifyrecover](https://linux.die.net/man/3/evp_pkey_verifyrecover)** (3)