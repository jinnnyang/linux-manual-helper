---
title: ustrupr(3) - Linux man page
source: "https://linux.die.net/man/3/ustrupr"
---

# ustrupr(3) - Linux man page

## Name

ustrupr - Replaces all letters with upper case. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrupr(char *s);**

## Description

This function replaces all lower case letters in 's' with upper case letters. Example:

```
char buffer[] = "lower case string";
allegro_message(ustrupr(buffer));
```

## Return Value

The return value is the value of 's'.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[utolower](https://linux.die.net/man/3/utolower)** (3)* , ***[ustrlwr](https://linux.die.net/man/3/ustrlwr)** (3)*