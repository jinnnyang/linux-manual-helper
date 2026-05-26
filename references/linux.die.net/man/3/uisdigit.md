---
title: uisdigit(3) - Linux man page
source: "https://linux.die.net/man/3/uisdigit"
---

# uisdigit(3) - Linux man page

## Name

uisdigit - Tells if a character is a digit. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uisdigit(int c);**

## Description

Returns nonzero if 'c' is a digit.

```
for (counter = 0; counter < ustrlen(text_string); counter++) {
   if (uisdigit(ugetat(text_string, counter)))
      usetat(text_string, counter, '*');
}
```

## See Also

***[uisspace](https://linux.die.net/man/3/uisspace)** (3)* , ***[ugetc](https://linux.die.net/man/3/ugetc)** (3)* , ***[usetc](https://linux.die.net/man/3/usetc)** (3)* , ***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[ucwidth](https://linux.die.net/man/3/ucwidth)** (3)* , ***[uisok](https://linux.die.net/man/3/uisok)** (3)*