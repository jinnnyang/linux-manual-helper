---
title: "ffsll(3): find first bit set in word - Linux man page"
source: "https://linux.die.net/man/3/ffsll"
---

# ffsll(3) - Linux man page

## Name

ffs, ffsl, ffsll - find first bit set in a word

## Synopsis

```
#include <strings.h>

int ffs(int   i  );

#include <string.h>

int ffsl(long int   i  );

int ffsll(long long int   i  );
```

Feature Test Macro Requirements for glibc (see **[feature_test_macros](https://linux.die.net/man/7/feature_test_macros)** (7)):

**ffs** ():
: Since glibc 2.12:
: _SVID_SOURCE || _BSD_SOURCE || _POSIX_C_SOURCE >= 200809L || _XOPEN_SOURCE >= 700 ||
: Before glibc 2.12:
: none

**ffsl** (), **ffsll** ():
: _GNU_SOURCE

## Description

The **ffs** () function returns the position of the first (least significant) bit set in the word *i* . The least significant bit is position 1 and the most significant position is, for example, 32 or 64. The functions **ffsll** () and **ffsl** () do the same but take arguments of possibly different size.

## Return Value

These functions return the position of the first bit set, or 0 if no bits are set in *i* .

## Conforming To

**ffs** (): 4.3BSD, POSIX.1-2001.

The **ffsl** () and **ffsll** () functions are glibc extensions.

## Notes

BSD systems have a prototype in *<[string.h](https://linux.die.net/include/string.h)>* .

## See Also

**[memchr](https://linux.die.net/man/3/memchr)** (3)