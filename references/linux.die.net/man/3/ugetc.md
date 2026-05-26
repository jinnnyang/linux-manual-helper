---
title: ugetc(3) - Linux man page
source: "https://linux.die.net/man/3/ugetc"
---

# ugetc(3) - Linux man page

## Name

ugetc - Low level helper function for reading Unicode text data. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int ugetc(const char *s);**

## Description

Low level helper function for reading Unicode text data. Example:

```
int first_unicode_letter = ugetc(text_string);
```

## Return Value

Returns the character pointed to by 's' in the current encoding format.

## See Also

***[ugetx](https://linux.die.net/man/3/ugetx)** (3)* , ***[usetc](https://linux.die.net/man/3/usetc)** (3)* , ***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[ucwidth](https://linux.die.net/man/3/ucwidth)** (3)* , ***[uisok](https://linux.die.net/man/3/uisok)** (3)*

## Referenced By

**[register_uformat](https://linux.die.net/man/3/register_uformat)** (3), **[set_uformat](https://linux.die.net/man/3/set_uformat)** (3), **[uisdigit](https://linux.die.net/man/3/uisdigit)** (3), **[uisspace](https://linux.die.net/man/3/uisspace)** (3), **[utolower](https://linux.die.net/man/3/utolower)** (3), **[utoupper](https://linux.die.net/man/3/utoupper)** (3)