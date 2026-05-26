---
title: "strfry(3): randomize string - Linux man page"
source: "https://linux.die.net/man/3/strfry"
---

# strfry(3) - Linux man page

## Name

strfry - randomize a string

## Synopsis

```
#define _GNU_SOURCE         /* See  feature_test_macros (7) */
#include <string.h>
char *strfry(char *string);
```

## Description

The **strfry** () function randomizes the contents of *string* by using ***[rand](https://linux.die.net/man/3/rand)** (3)* to randomly swap characters in the string. The result is an anagram of *string* .

## Return Value

The **strfry** () functions returns a pointer to the randomized string.

## Conforming to

The **strfry** () function is unique to the GNU C Library.

## See Also

***[memfrob](https://linux.die.net/man/3/memfrob)** (3)* , ***[string](https://linux.die.net/man/3/string)** (3)*