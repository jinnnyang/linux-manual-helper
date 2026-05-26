---
title: ustrtod(3) - Linux man page
source: "https://linux.die.net/man/3/ustrtod"
---

# ustrtod(3) - Linux man page

## Name

ustrtod - Converts a string into a floating point number. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**double ustrtod(const char *s, char **endp);**

## Description

This function converts as many characters of 's' that look like a floating point number into one, and sets '*endp' to point to the first unused character, if 'endp' is not a NULL pointer. Example:

```
char *endp, *string = "456.203 askdfg";
double number = ustrtod(string, &endp);
```

## Return Value

Returns the string converted as a value of type 'double'. If nothing was converted, returns zero with *endp pointing to the beginning of s.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrtol](https://linux.die.net/man/3/ustrtol)** (3)* , ***[uatof](https://linux.die.net/man/3/uatof)** (3)*