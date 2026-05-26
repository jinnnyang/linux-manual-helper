---
title: "err_print_errors_fp(3): print error messages - Linux man page"
source: "https://linux.die.net/man/3/err_print_errors_fp"
---

# err_print_errors_fp(3) - Linux man page

## Name

ERR_print_errors, ERR_print_errors_fp - print error messages

## Synopsis

```
#include <openssl/err.h>

void ERR_print_errors(BIO *bp);
void ERR_print_errors_fp(FILE *fp);
```

## Description

*ERR_print_errors()* is a convenience function that prints the error strings for all errors that OpenSSL has recorded to **bp** , thus emptying the error queue.

*ERR_print_errors_fp()* is the same, except that the output goes to a **FILE** .

The error strings will have the following format:

```
[pid]:error:[error code]:[library name]:[function name]:[reason string]:[file name]:[line]:[optional text message]
```

*error code* is an 8 digit hexadecimal number. *library name* , *function name* and *reason string* are ASCII text, as is *optional text message* if one was set for the respective error code.

If there is no text string registered for the given error code, the error string will contain the numeric code.

## Return Values

*ERR_print_errors()* and *ERR_print_errors_fp()* return no values.

## See Also

**[err](https://linux.die.net/man/3/err)** (3), **[err_error_string](https://linux.die.net/man/3/err_error_string)** (3), **[err_get_error](https://linux.die.net/man/3/err_get_error)** (3), **[err_load_crypto_strings](https://linux.die.net/man/3/err_load_crypto_strings)** (3), **[ssl_load_error_strings](https://linux.die.net/man/3/ssl_load_error_strings)** (3)

## History

*ERR_print_errors()* and *ERR_print_errors_fp()* are available in all versions of SSLeay and OpenSSL.