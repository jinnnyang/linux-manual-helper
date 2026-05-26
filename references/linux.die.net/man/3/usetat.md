---
title: usetat(3) - Linux man page
source: "https://linux.die.net/man/3/usetat"
---

# usetat(3) - Linux man page

## Name

usetat - Replaces a character in a string. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int usetat(char *s, int index, int c);**

## Description

Replaces the character at the specified index in the string with value 'c', handling any adjustments for variable width data (ie. if 'c' encodes to a different width than the previous value at that location). If 'index' is negative, it counts backward from the end of the string. Example:

```
usetat(text_string, 2, letter_a);
```

## Return Value

Returns the number of bytes by which the trailing part of the string was moved. This is of interest only with text encoding formats where characters have a variable length, like UTF-8.

## See Also

***[uoffset](https://linux.die.net/man/3/uoffset)** (3)* , ***[ugetat](https://linux.die.net/man/3/ugetat)** (3)* , ***[uinsert](https://linux.die.net/man/3/uinsert)** (3)* , ***[uremove](https://linux.die.net/man/3/uremove)** (3)*

## Referenced By

**[set_uformat](https://linux.die.net/man/3/set_uformat)** (3)