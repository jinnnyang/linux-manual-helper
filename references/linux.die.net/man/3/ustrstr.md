---
title: ustrstr(3) - Linux man page
source: "https://linux.die.net/man/3/ustrstr"
---

# ustrstr(3) - Linux man page

## Name

ustrstr - Finds the first occurence of a string in another one. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrstr(const char *s1, const char *s2);**

## Description

This function finds the first occurence of string 's2' in string 's1'. Example:

```
char *p = ustrstr("hello world", "world");
```

## Return Value

Returns a pointer within 's1', or NULL if 's2' wasn't found.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrchr](https://linux.die.net/man/3/ustrchr)** (3)* , ***[ustrrchr](https://linux.die.net/man/3/ustrrchr)** (3)* , ***[ustrpbrk](https://linux.die.net/man/3/ustrpbrk)** (3)* , ***[ustrtok](https://linux.die.net/man/3/ustrtok)** (3)*