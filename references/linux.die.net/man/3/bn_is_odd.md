---
title: "bn_is_odd(3): BIGNUM comparison/test functions - Linux man pagetemu"
source: "https://linux.die.net/man/3/bn_is_odd"
---

# bn_is_odd(3) - Linux man page

## Name

BN_cmp, BN_ucmp, BN_is_zero, BN_is_one, BN_is_word, BN_is_odd - BIGNUM comparison and test functions

## Synopsis

```
#include <openssl/bn.h>

int BN_cmp(BIGNUM *a, BIGNUM *b);
int BN_ucmp(BIGNUM *a, BIGNUM *b);

int BN_is_zero(BIGNUM *a);
int BN_is_one(BIGNUM *a);
int BN_is_word(BIGNUM *a, BN_ULONG w);
int BN_is_odd(BIGNUM *a);
```

## Description

*BN_cmp()* compares the numbers **a** and **b** . *BN_ucmp()* compares their absolute values.

*BN_is_zero()* , *BN_is_one()* and *BN_is_word()* test if **a** equals 0, 1, or **w** respectively. *BN_is_odd()* tests if a is odd.

*BN_is_zero()* , *BN_is_one()* , *BN_is_word()* and *BN_is_odd()* are macros.

## Return Values

*BN_cmp()* returns -1 if **a** < **b** , 0 if **a** == **b** and 1 if **a** > **b** . *BN_ucmp()* is the same using the absolute values of **a** and **b** .

*BN_is_zero()* , *BN_is_one() BN_is_word()* and *BN_is_odd()* return 1 if the condition is true, 0 otherwise.

## See Also

**[bn](https://linux.die.net/man/3/bn)** (3)

## History

*BN_cmp()* , *BN_ucmp()* , *BN_is_zero()* , *BN_is_one()* and *BN_is_word()* are available in all versions of SSLeay and OpenSSL. *BN_is_odd()* was added in SSLeay 0.8.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKWJvFDirkgPswtCnmuF76A&pixel=true) ![https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4f43cc9f36c54f1ea06be62091a28edb-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/c84834c6f1d14225a523f0c445680b03-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/845638fd-5cb3-4676-a118-450e5421f1b6.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)