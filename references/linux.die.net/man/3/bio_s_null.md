---
title: "bio_s_null(3): null data sink - Linux man page"
source: "https://linux.die.net/man/3/bio_s_null"
---

# bio_s_null(3) - Linux man page

## Name

BIO_s_null - null data sink

## Synopsis

```
#include <openssl/bio.h>

BIO_METHOD *   BIO_s_null(void);
```

## Description

*BIO_s_null()* returns the null sink BIO method. Data written to the null sink is discarded, reads return EOF .

## Notes

A null sink BIO behaves in a similar manner to the Unix /dev/null device.

A null bio can be placed on the end of a chain to discard any data passed through it.

A null sink is useful if, for example, an application wishes to digest some data by writing through a digest bio but not send the digested data anywhere. Since a BIO chain must normally include a source/sink BIO this can be achieved by adding a null sink BIO to the end of the chain

## Return Values

*BIO_s_null()* returns the null sink BIO method.

## See Also

TBA

## Referenced By

**[bio](https://linux.die.net/man/3/bio)** (3)