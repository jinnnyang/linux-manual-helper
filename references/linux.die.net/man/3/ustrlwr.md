---
title: ustrlwr(3) - Linux man page
source: "https://linux.die.net/man/3/ustrlwr"
---

# ustrlwr(3) - Linux man page

## Name

ustrlwr - Replaces all letters with lower case. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrlwr(char *s);**

## Description

This function replaces all upper case letters in 's' with lower case letters. Example:

```
char buffer[] = "UPPER CASE STRING";
allegro_message(ustrlwr(buffer));
```

## Return Value

The return value is the value of 's'.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[utolower](https://linux.die.net/man/3/utolower)** (3)* , ***[ustrupr](https://linux.die.net/man/3/ustrupr)** (3)*