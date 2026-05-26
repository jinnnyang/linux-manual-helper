---
title: uremove(3) - Linux man page
source: "https://linux.die.net/man/3/uremove"
---

# uremove(3) - Linux man page

## Name

uremove - Removes a character from a string. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uremove(char *s, int index);**

## Description

Removes the character at the specified 'index' within the string, sliding the rest of the data back to fill the gap. If 'index' is negative, it counts backward from the end of the string. Example:

```
int length_in_bytes = ustrsizez(text_string);
...
length_in_bytes -= uremove(text_string, -1);
```

## Return Value

Returns the number of bytes by which the trailing part of the string was moved.

## See Also

***[uoffset](https://linux.die.net/man/3/uoffset)** (3)* , ***[ugetat](https://linux.die.net/man/3/ugetat)** (3)* , ***[usetat](https://linux.die.net/man/3/usetat)** (3)* , ***[uinsert](https://linux.die.net/man/3/uinsert)** (3)*

## Referenced By

**[set_uformat](https://linux.die.net/man/3/set_uformat)** (3)