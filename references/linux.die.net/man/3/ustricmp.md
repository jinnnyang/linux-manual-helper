---
title: ustricmp(3) - Linux man page
source: "https://linux.die.net/man/3/ustricmp"
---

# ustricmp(3) - Linux man page

## Name

ustricmp - Compares two strings ignoring case. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int ustricmp(const char *s1, const char *s2);**

## Description

This function compares 's1' and 's2', ignoring case. Example:

```
if (ustricmp(string, user_input) == 0) {
   /* string and user_input are equal (ignoring case) */
}
```

## Return Value

Returns zero if the strings are equal, a positive number if 's1' comes after 's2' in the ASCII collating sequence, else a negative number.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrsize](https://linux.die.net/man/3/ustrsize)** (3)* , ***[ustrsizez](https://linux.die.net/man/3/ustrsizez)** (3)* , ***[ustrnicmp](https://linux.die.net/man/3/ustrnicmp)** (3)* , ***[ustrcmp](https://linux.die.net/man/3/ustrcmp)** (3)* , ***[ustrncmp](https://linux.die.net/man/3/ustrncmp)** (3)* , ***[exconfig](https://linux.die.net/man/3/exconfig)** (3)*