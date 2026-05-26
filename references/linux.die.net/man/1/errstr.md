---
title: "errstr(1): lookup error codes - Linux man page"
source: "https://linux.die.net/man/1/errstr"
---

# errstr(1) - Linux man page

## Name

errstr - lookup error codes

## Synopsis

**openssl errstr error_code**

## Description

Sometimes an application will not load error message and only numerical forms will be available. The **errstr** utility can be used to display the meaning of the hex code. The hex code is the hex digits after the second colon.

## Example

The error code:

```
27594:error:2006D080: lib (32): func (109): reason (128):bss_file.c:107:
```

can be displayed with:

```
openssl errstr 2006D080
```

to produce the error message:

```
error:2006D080:BIO routines:BIO_new_file:no such file
```

## See Also

**[err](https://linux.die.net/man/3/err)** (3), **[err_load_crypto_strings](https://linux.die.net/man/3/err_load_crypto_strings)** (3), **[ssl_load_error_strings](https://linux.die.net/man/3/ssl_load_error_strings)** (3)