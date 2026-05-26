---
title: "strcasestr(3): locate substring - Linux man page"
source: "https://linux.die.net/man/3/strcasestr"
---

# strcasestr(3) - Linux man page

## Name

strstr, strcasestr - locate a substring

## Synopsis

```
#include <string.h>
char *strstr(const char *haystack, const char *needle);
#define _GNU_SOURCE         /* See  feature_test_macros (7) */
#include <string.h>
char *strcasestr(const char *haystack, const char *needle);
```

## Description

The **strstr** () function finds the first occurrence of the substring *needle* in the string *haystack* . The terminating null bytes (aq\0aq) are not compared.

The **strcasestr** () function is like **strstr** (), but ignores the case of both arguments.

## Return Value

These functions return a pointer to the beginning of the substring, or NULL if the substring is not found.

## Conforming to

The **strstr** () function conforms to C89 and C99. The **strcasestr** () function is a nonstandard extension.

## Bugs

Early versions of Linux libc (like 4.5.26) would not allow an empty *needle* argument for **strstr** (). Later versions (like 4.6.27) work correctly, and return *haystack* when *needle* is empty.

## See Also

***[index](https://linux.die.net/man/3/index)** (3)* , ***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[rindex](https://linux.die.net/man/3/rindex)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strchr](https://linux.die.net/man/3/strchr)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* , ***[strsep](https://linux.die.net/man/3/strsep)** (3)* , ***[strspn](https://linux.die.net/man/3/strspn)** (3)* , ***[strtok](https://linux.die.net/man/3/strtok)** (3)* , ***[wcsstr](https://linux.die.net/man/3/wcsstr)** (3)*