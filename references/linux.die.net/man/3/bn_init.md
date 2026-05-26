---
title: "bn_init(3): allocate/free BIGNUMs - Linux man pagetemu"
source: "https://linux.die.net/man/3/bn_init"
---

# bn_init(3) - Linux man page

## Name

BN_new, BN_init, BN_clear, BN_free, BN_clear_free - allocate and free BIGNUMs

## Synopsis

```
#include <openssl/bn.h>

BIGNUM *BN_new(void);

void BN_init(BIGNUM *);

void BN_clear(BIGNUM *a);

void BN_free(BIGNUM *a);

void BN_clear_free(BIGNUM *a);
```

## Description

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEKWJvFDirkgPswtCnmuF76A&pixel=true) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fmket/24d61dfbfb7c4d6030451d0027349eb4.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d65267f2-19b1-4626-8181-a16625620d7f.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/temu-avi/image-crop/e48a8d17-7b4f-4ab4-bd33-1eb91bd1576d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTlNa0sSOdOrkobpZz18MG085R9j8jOr-YQQJW6PllW20IjiDRKZFxuTkJqfyOd8vLz0K-Ea4cw0dskzL4nTt2gkOoD6g)

*BN_new()* allocates and initializes a **BIGNUM** structure. *BN_init()* initializes an existing uninitialized **BIGNUM** .

*BN_clear()* is used to destroy sensitive data such as keys when they are no longer needed. It erases the memory used by **a** and sets it to the value 0.

*BN_free()* frees the components of the **BIGNUM** , and if it was created by *BN_new()* , also the structure itself. *BN_clear_free()* additionally overwrites the data before the memory is returned to the system.

## Return Values

*BN_new()* returns a pointer to the **BIGNUM** . If the allocation fails, it returns **NULL** and sets an error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3).

*BN_init()* , *BN_clear()* , *BN_free()* and *BN_clear_free()* have no return values.

## See Also

**[bn](https://linux.die.net/man/3/bn)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3)

## History

*BN_new()* , *BN_clear()* , *BN_free()* and *BN_clear_free()* are available in all versions on SSLeay and OpenSSL. *BN_init()* was added in SSLeay 0.9.1b.