---
title: strcasecmp(3) - Linux man page
source: "https://linux.die.net/man/3/strcasecmp"
---

# strcasecmp(3) - Linux man page

## Name

strcasecmp, strncasecmp - compare two strings ignoring case

## Synopsis

```
#include <strings.h>
int strcasecmp(const char *s1, const char *s2);
int strncasecmp(const char *s1, const char *s2, size_t n);
```

## Description

The **strcasecmp** () function compares the two strings *s1* and *s2* , ignoring the case of the characters. It returns an integer less than, equal to, or greater than zero if *s1* is found, respectively, to be less than, to match, or be greater than *s2* .

The **strncasecmp** () function is similar, except it only compares the first *n* bytes of *s1* .

## Return Value

The **strcasecmp** () and **strncasecmp** () functions return an integer less than, equal to, or greater than zero if *s1* (or the first *n* bytes thereof) is found, respectively, to be less than, to match, or be greater than *s2* .

## Conforming to

4.4BSD, POSIX.1-2001.

## See Also

***[bcmp](https://linux.die.net/man/3/bcmp)** (3)* , ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strncmp](https://linux.die.net/man/3/strncmp)** (3)* , ***[wcscasecmp](https://linux.die.net/man/3/wcscasecmp)** (3)* , ***[wcsncasecmp](https://linux.die.net/man/3/wcsncasecmp)** (3)*

## Referenced By

**[curl_strequal](https://linux.die.net/man/3/curl_strequal)** (3), **[strstr](https://linux.die.net/man/3/strstr)** (3), **[strverscmp](https://linux.die.net/man/3/strverscmp)** (3), **[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)