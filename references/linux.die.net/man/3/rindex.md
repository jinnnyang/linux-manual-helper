---
title: "rindex(3): locate char in string - Linux man page"
source: "https://linux.die.net/man/3/rindex"
---

# rindex(3) - Linux man page

## Name

index, rindex - locate character in string

## Synopsis

```
#include <strings.h>
char *index(const char *s, int c);
char *rindex(const char *s, int c);
```

## Description

The **index** () function returns a pointer to the first occurrence of the character *c* in the string *s* .

The **rindex** () function returns a pointer to the last occurrence of the character *c* in the string *s* .

The terminating null byte (aq\0aq) is considered to be a part of the strings.

## Return Value

The **index** () and **rindex** () functions return a pointer to the matched character or NULL if the character is not found.

## Conforming to

4.3BSD; marked as LEGACY in POSIX.1-2001. POSIX.1-2008 removes the specifications of **index** () and **rindex** (), recommending ***[strchr](https://linux.die.net/man/3/strchr)** (3)* and ***[strrchr](https://linux.die.net/man/3/strrchr)** (3)* instead.

## See Also

***[memchr](https://linux.die.net/man/3/memchr)** (3)* , ***[strchr](https://linux.die.net/man/3/strchr)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)* , ***[strpbrk](https://linux.die.net/man/3/strpbrk)** (3)* , ***[strrchr](https://linux.die.net/man/3/strrchr)** (3)* , ***[strsep](https://linux.die.net/man/3/strsep)** (3)* , ***[strspn](https://linux.die.net/man/3/strspn)** (3)* , ***[strstr](https://linux.die.net/man/3/strstr)** (3)* , ***[strtok](https://linux.die.net/man/3/strtok)** (3)*

## Referenced By

**[strrstr](https://linux.die.net/man/3/strrstr)** (3), **[strtok_r](https://linux.die.net/man/3/strtok_r)** (3)