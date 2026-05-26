---
title: "rsa_free(3): allocate/free RSA objects - Linux man page"
source: "https://linux.die.net/man/3/rsa_free"
---

# rsa_free(3) - Linux man page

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