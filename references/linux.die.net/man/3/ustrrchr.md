---
title: ustrrchr(3) - Linux man page
source: "https://linux.die.net/man/3/ustrrchr"
---

# ustrrchr(3) - Linux man page

## Name

ustrrchr - Finds the last occurence of a character in a string. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrrchr(const char *s, int c);**

## Description

Finds the last occurrence of the character 'c' in the string 's'. Example:

```
char *p = ustrrchr("one,two,three,four", ',');
```

## Return Value

Returns a pointer fo the last occurrence of 'c' in 's', or NULL if no match was found.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrchr](https://linux.die.net/man/3/ustrchr)** (3)* , ***[ustrstr](https://linux.die.net/man/3/ustrstr)** (3)* , ***[ustrpbrk](https://linux.die.net/man/3/ustrpbrk)** (3)* , ***[ustrtok](https://linux.die.net/man/3/ustrtok)** (3)*