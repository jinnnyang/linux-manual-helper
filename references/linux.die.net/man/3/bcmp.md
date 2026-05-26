---
title: "bcmp(3): compare byte sequences - Linux man page"
source: "https://linux.die.net/man/3/bcmp"
---

# bcmp(3) - Linux man page

## Name

bcmp - compare byte sequences

## Synopsis

```
#include <strings.h>
int bcmp(const void *s1, const void *s2, size_t n);
```

## Description

The **bcmp** () function compares the two byte sequences *s1* and *s2* of length *n* each. If they are equal, and in particular if *n* is zero, **bcmp** () returns 0. Otherwise it returns a nonzero result.

## Return Value

The **bcmp** () function returns 0 if the byte sequences are equal, otherwise a nonzero result is returned.

## Conforming to

4.3BSD. This function is deprecated (marked as LEGACY in POSIX.1-2001): use ***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* in new programs. POSIX.1-2008 removes the specification of **bcmp** ().

## See Also

***[memcmp](https://linux.die.net/man/3/memcmp)** (3)* , ***[strcasecmp](https://linux.die.net/man/3/strcasecmp)** (3)* , ***[strcmp](https://linux.die.net/man/3/strcmp)** (3)* , ***[strcoll](https://linux.die.net/man/3/strcoll)** (3)* , ***[strncasecmp](https://linux.die.net/man/3/strncasecmp)** (3)* , ***[strncmp](https://linux.die.net/man/3/strncmp)** (3)*

## Referenced By

**[bstring](https://linux.die.net/man/3/bstring)** (3), **[strxfrm](https://linux.die.net/man/3/strxfrm)** (3)