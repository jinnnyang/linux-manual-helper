---
title: ustrnicmp(3) - Linux man page
source: "https://linux.die.net/man/3/ustrnicmp"
---

# ustrnicmp(3) - Linux man page

## Name

ustrnicmp - Compares up to n letters of two strings ignoring case. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int ustrnicmp(const char *s1, const char *s2, int n);**

## Description

This function compares up to 'n' characters of 's1' and 's2', ignoring case. Example:

```
if (ustrnicmp(prefix, long_string, ustrlen(prefix)) == 0) {
   /* long_string starts with prefix (ignoring case) */
}
```

## Return Value

Returns zero if the strings are equal, a positive number if 's1' comes after 's2' in the ASCII collating sequence, else a negative number.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrsize](https://linux.die.net/man/3/ustrsize)** (3)* , ***[ustrsizez](https://linux.die.net/man/3/ustrsizez)** (3)* , ***[ustricmp](https://linux.die.net/man/3/ustricmp)** (3)* , ***[ustrcmp](https://linux.die.net/man/3/ustrcmp)** (3)* , ***[ustrncmp](https://linux.die.net/man/3/ustrncmp)** (3)*