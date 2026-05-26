---
title: ustrpbrk(3) - Linux man page
source: "https://linux.die.net/man/3/ustrpbrk"
---

# ustrpbrk(3) - Linux man page

## Name

ustrpbrk - Finds the first character that matches any in a set. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrpbrk(const char *s, const char *set);**

## Description

This function finds the first character in 's' that matches any character in 'set'. Example:

```
char *p = ustrpbrk("one,two-three.four", "-. ");
```

## Return Value

Returns a pointer to the first match, or NULL if none are found.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrchr](https://linux.die.net/man/3/ustrchr)** (3)* , ***[ustrrchr](https://linux.die.net/man/3/ustrrchr)** (3)* , ***[ustrstr](https://linux.die.net/man/3/ustrstr)** (3)* , ***[ustrtok](https://linux.die.net/man/3/ustrtok)** (3)*