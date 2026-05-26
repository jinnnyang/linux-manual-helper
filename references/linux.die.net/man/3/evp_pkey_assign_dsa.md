---
title: evp_pkey_assign_dsa(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/evp_pkey_assign_dsa"
---

# evp_pkey_assign_dsa(3) - Linux man page

## Name

EVP_PKEY_set1_RSA, EVP_PKEY_set1_DSA, EVP_PKEY_set1_DH, EVP_PKEY_set1_EC_KEY, EVP_PKEY_get1_RSA, EVP_PKEY_get1_DSA, EVP_PKEY_get1_DH, EVP_PKEY_get1_EC_KEY, EVP_PKEY_assign_RSA, EVP_PKEY_assign_DSA, EVP_PKEY_assign_DH, EVP_PKEY_assign_EC_KEY, EVP_PKEY_type - EVP_PKEY assignment functions.

## Synopsis

```
#include <openssl/evp.h>

int EVP_PKEY_set1_RSA(EVP_PKEY *pkey,RSA *key);
int EVP_PKEY_set1_DSA(EVP_PKEY *pkey,DSA *key);
int EVP_PKEY_set1_DH(EVP_PKEY *pkey,DH *key);
int EVP_PKEY_set1_EC_KEY(EVP_PKEY *pkey,EC_KEY *key);

RSA *EVP_PKEY_get1_RSA(EVP_PKEY *pkey);
DSA *EVP_PKEY_get1_DSA(EVP_PKEY *pkey);
DH *EVP_PKEY_get1_DH(EVP_PKEY *pkey);
EC_KEY *EVP_PKEY_get1_EC_KEY(EVP_PKEY *pkey);

int EVP_PKEY_assign_RSA(EVP_PKEY *pkey,RSA *key);
int EVP_PKEY_assign_DSA(EVP_PKEY *pkey,DSA *key);
int EVP_PKEY_assign_DH(EVP_PKEY *pkey,DH *key);
int EVP_PKEY_assign_EC_KEY(EVP_PKEY *pkey,EC_KEY *key);

int EVP_PKEY_type(int type);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEMH1b6Nrqr_t0ygbxUhOTFE&pixel=true) ![https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/5b5e3822feec402c827881fe61c9cd8e-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/79ec15e2-4a41-43d1-9702-e4fd8ad52710.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQl6YmYvpyz3hwPdL4skLyndVxMaJqIfi61Hvr9TCr4FTuGcqcJYtoSAiW4cGI8-GaaQqjN-FrCiTvQCnhUMCnalb49jw)

*EVP_PKEY_set1_RSA()* , *EVP_PKEY_set1_DSA()* , *EVP_PKEY_set1_DH()* and *EVP_PKEY_set1_EC_KEY()* set the key referenced by **pkey** to **key** .

*EVP_PKEY_get1_RSA()* , *EVP_PKEY_get1_DSA()* , *EVP_PKEY_get1_DH()* and *EVP_PKEY_get1_EC_KEY()* return the referenced key in **pkey** or **NULL** if the key is not of the correct type.

*EVP_PKEY_assign_RSA() EVP_PKEY_assign_DSA()* , *EVP_PKEY_assign_DH()* and *EVP_PKEY_assign_EC_KEY()* also set the referenced key to **key** however these use the supplied **key** internally and so **key** will be freed when the parent **pkey** is freed.

*EVP_PKEY_type()* returns the type of key corresponding to the value **type** . The type of a key can be obtained with EVP_PKEY_type(pkey->type). The return value will be EVP_PKEY_RSA , EVP_PKEY_DSA , EVP_PKEY_DH or EVP_PKEY_EC for the corresponding key types or NID_undef if the key type is unassigned.

## Notes

In accordance with the OpenSSL naming convention the key obtained from or assigned to the **pkey** using the **1** functions must be freed as well as **pkey** .

*EVP_PKEY_assign_RSA() EVP_PKEY_assign_DSA()* , *EVP_PKEY_assign_DH() EVP_PKEY_assign_EC_KEY()* are implemented as macros.

## Return Values

*EVP_PKEY_set1_RSA()* , *EVP_PKEY_set1_DSA()* , *EVP_PKEY_set1_DH()* and *EVP_PKEY_set1_EC_KEY()* return 1 for success or 0 for failure.

*EVP_PKEY_get1_RSA()* , *EVP_PKEY_get1_DSA()* , *EVP_PKEY_get1_DH()* and *EVP_PKEY_get1_EC_KEY()* return the referenced key or **NULL** if an error occurred.

*EVP_PKEY_assign_RSA() EVP_PKEY_assign_DSA()* , *EVP_PKEY_assign_DH()* and *EVP_PKEY_assign_EC_KEY()* return 1 for success and 0 for failure.

## See Also

**[evp_pkey_new](https://linux.die.net/man/3/evp_pkey_new)** (3)

## History

TBA