---
title: iconv_close(3) - Linux man page
source: "https://linux.die.net/man/3/iconv_close"
---

# iconv_close(3) - Linux man page

## Name

iconv_close - deallocate descriptor for character set conversion

## Synopsis

```
#include <iconv.h>
int iconv_close(iconv_t cd);
```

## Description

The **iconv_close** () function deallocates a conversion descriptor *cd* previously allocated using ***[iconv_open](https://linux.die.net/man/3/iconv_open)** (3)* .

## Return Value

When successful, the **iconv_close** () function returns 0. In case of error, it sets *errno* and returns -1.

## Versions

This function is available in glibc since version 2.1.

## Conforming to

UNIX98, POSIX.1-2001.

## See Also

***[iconv](https://linux.die.net/man/3/iconv)** (3)* , ***[iconv_open](https://linux.die.net/man/3/iconv_open)** (3)*