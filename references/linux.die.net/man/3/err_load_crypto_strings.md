---
title: err_load_crypto_strings(3) - Linux man page
source: "https://linux.die.net/man/3/err_load_crypto_strings"
---

# err_load_crypto_strings(3) - Linux man page

## Name

ERR_load_crypto_strings, SSL_load_error_strings, ERR_free_strings - load and free error strings

## Synopsis

```
#include <openssl/err.h>

void ERR_load_crypto_strings(void);
void ERR_free_strings(void);

#include <openssl/ssl.h>

void SSL_load_error_strings(void);
```

## Description

*ERR_load_crypto_strings()* registers the error strings for all **libcrypto** functions. *SSL_load_error_strings()* does the same, but also registers the **libssl** error strings.

One of these functions should be called before generating textual error messages. However, this is not required when memory usage is an issue.

*ERR_free_strings()* frees all previously loaded error strings.

## Return Values

*ERR_load_crypto_strings()* , *SSL_load_error_strings()* and *ERR_free_strings()* return no values.

## See Also

**[err](https://linux.die.net/man/3/err)** (3), **[err_error_string](https://linux.die.net/man/3/err_error_string)** (3)

## History

*ERR_load_error_strings()* , *SSL_load_error_strings()* and *ERR_free_strings()* are available in all versions of SSLeay and OpenSSL.

## Referenced By

**[err_print_errors](https://linux.die.net/man/3/err_print_errors)** (3), **[errstr](https://linux.die.net/man/1/errstr)** (1)