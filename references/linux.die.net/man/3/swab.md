---
title: "swab(3): swap adjacent bytes - Linux man page"
source: "https://linux.die.net/man/3/swab"
---

# swab(3) - Linux man page

## Name

swab - swap adjacent bytes

## Synopsis

```
#define _XOPEN_SOURCE       /* See  feature_test_macros (7) */#include <unistd.h>
void swab(const void *from, void *to, ssize_t n);
```

## Description

The **swab** () function copies *n* bytes from the array pointed to by *from* to the array pointed to by *to* , exchanging adjacent even and odd bytes. This function is used to exchange data between machines that have different low/high byte ordering.

This function does nothing when *n* is negative. When *n* is positive and odd, it handles *n-1* bytes as above, and does something unspecified with the last byte. (In other words, *n* should be even.)

## Return Value

The **swab** () function returns no value.

## Conforming to

SVr4, 4.3BSD, POSIX.1-2001.

## See Also

***[bstring](https://linux.die.net/man/3/bstring)** (3)*

## Referenced By

**[bzero](https://linux.die.net/man/3/bzero)** (3), **[memset](https://linux.die.net/man/3/memset)** (3)