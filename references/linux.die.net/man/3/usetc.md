---
title: usetc(3) - Linux man page
source: "https://linux.die.net/man/3/usetc"
---

# usetc(3) - Linux man page

## Name

usetc - Low level helper function for writing Unicode text data. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int usetc(char *s, int c);**

## Description

Low level helper function for writing Unicode text data. Writes the character 'c' to the address pointed to by 's'.

## Return Value

Returns the number of bytes written, which is equal to the width of the character in the current encoding format.

## See Also

***[ugetc](https://linux.die.net/man/3/ugetc)** (3)* , ***[ugetx](https://linux.die.net/man/3/ugetx)** (3)* , ***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[ucwidth](https://linux.die.net/man/3/ucwidth)** (3)* , ***[uisok](https://linux.die.net/man/3/uisok)** (3)*

## Referenced By

**[register_uformat](https://linux.die.net/man/3/register_uformat)** (3), **[set_uformat](https://linux.die.net/man/3/set_uformat)** (3), **[uisdigit](https://linux.die.net/man/3/uisdigit)** (3), **[uisspace](https://linux.die.net/man/3/uisspace)** (3), **[utolower](https://linux.die.net/man/3/utolower)** (3), **[utoupper](https://linux.die.net/man/3/utoupper)** (3)