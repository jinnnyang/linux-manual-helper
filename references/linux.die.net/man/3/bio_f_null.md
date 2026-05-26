---
title: "bio_f_null(3): null filter - Linux man page"
source: "https://linux.die.net/man/3/bio_f_null"
---

# bio_f_null(3) - Linux man page

## Name

BIO_f_null - null filter

## Synopsis

```
#include <openssl/bio.h>

BIO_METHOD *   BIO_f_null(void);
```

## Description

*BIO_f_null()* returns the null filter BIO method. This is a filter BIO that does nothing.

All requests to a null filter BIO are passed through to the next BIO in the chain: this means that a BIO chain containing a null filter BIO behaves just as though the BIO was not there.

## Notes

As may be apparent a null filter BIO is not particularly useful.

## Return Values

*BIO_f_null()* returns the null filter BIO method.

## See Also

TBA

## Referenced By

**[bio](https://linux.die.net/man/3/bio)** (3)