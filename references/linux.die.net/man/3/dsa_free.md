---
title: "dsa_free(3): allocate/free DSA objects - Linux man pagetemu"
source: "https://linux.die.net/man/3/dsa_free"
---

# dsa_free(3) - Linux man page

## Name

DSA_new, DSA_free - allocate and free DSA objects

## Synopsis

```
#include <openssl/dsa.h>

DSA* DSA_new(void);

void DSA_free(DSA *dsa);
```

## Description

*DSA_new()* allocates and initializes a **DSA** structure. It is equivalent to calling DSA_new_method( NULL ).

*DSA_free()* frees the **DSA** structure and its components. The values are erased before the memory is returned to the system.

## Return Values

If the allocation fails, *DSA_new()* returns **NULL** and sets an error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3). Otherwise it returns a pointer to the newly allocated structure.

*DSA_free()* returns no value.

## See Also

**[dsa](https://linux.die.net/man/3/dsa)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[dsa_generate_parameters](https://linux.die.net/man/3/dsa_generate_parameters)** (3), **[dsa_generate_key](https://linux.die.net/man/3/dsa_generate_key)** (3)

## History

*DSA_new()* and *DSA_free()* are available in all versions of SSLeay and OpenSSL.

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEFEM4YmWU0TCuw_YGV2k6A4&pixel=true) ![https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/90aca99a-2ed6-4ca9-abfa-c9c3f714eb76.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/fb913d9b26fa571c527fce416c2e72fc.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaSAVBbJzWaY3gyGlS9HkQ-nAfjWue8nW3FH-c1MDVaceSdQsRnhwrLGd8-hB1FyETZXJwYJZSMu8fLlgLGVpby6ehPJUQ)