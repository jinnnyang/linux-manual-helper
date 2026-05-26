---
title: "rsa_new(3): allocate/free RSA objects - Linux man pagetemu"
source: "https://linux.die.net/man/3/rsa_new"
---

# rsa_new(3) - Linux man page

## Name

RSA_new, RSA_free - allocate and free RSA objects

## Synopsis

```
#include <openssl/rsa.h>

RSA * RSA_new(void);

void RSA_free(RSA *rsa);
```

## Description

*RSA_new()* allocates and initializes an **RSA** structure. It is equivalent to calling RSA_new_method( NULL ).

*RSA_free()* frees the **RSA** structure and its components. The key is erased before the memory is returned to the system.

## Return Values

If the allocation fails, *RSA_new()* returns **NULL** and sets an error code that can be obtained by **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3). Otherwise it returns a pointer to the newly allocated structure.

*RSA_free()* returns no value.

## See Also

**[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[rsa](https://linux.die.net/man/3/rsa)** (3), **[rsa_generate_key](https://linux.die.net/man/3/rsa_generate_key)** (3), **[rsa_new_method](https://linux.die.net/man/3/rsa_new_method)** (3)

## History

*RSA_new()* and *RSA_free()* are available in all versions of SSLeay and OpenSSL.

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEAa-msiefbc-ANrjDWtnNIk&pixel=true) ![https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/local-image/s118/21a4885b68/46b114e3-814f-4558-ba66-ab1310a55135_1024x1024.png?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/f4d2a316b38b4f509944f859cf160ce7-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/a1116910a2d94d9a84f5398b77e28496-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/d1325853-6718-4d09-a2de-c0663987e7a8.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1)