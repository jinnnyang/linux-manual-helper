---
title: ucwidth(3) - Linux man page
source: "https://linux.die.net/man/3/ucwidth"
---

# ucwidth(3) - Linux man page

## Name

ucwidth - Low level helper function for testing Unicode text data. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int ucwidth(int c);**

## Description

Low level helper function for testing Unicode text data.

## Return Value

Returns the number of bytes that would be occupied by the specified character value, when encoded in the current format.

## See Also

***[uwidth_max](https://linux.die.net/man/3/uwidth_max)** (3)* , ***[ugetc](https://linux.die.net/man/3/ugetc)** (3)* , ***[ugetx](https://linux.die.net/man/3/ugetx)** (3)* , ***[usetc](https://linux.die.net/man/3/usetc)** (3)* , ***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[uisok](https://linux.die.net/man/3/uisok)** (3)*

## Referenced By

**[register_uformat](https://linux.die.net/man/3/register_uformat)** (3), **[set_uformat](https://linux.die.net/man/3/set_uformat)** (3), **[uisdigit](https://linux.die.net/man/3/uisdigit)** (3), **[uisspace](https://linux.die.net/man/3/uisspace)** (3), **[utolower](https://linux.die.net/man/3/utolower)** (3), **[utoupper](https://linux.die.net/man/3/utoupper)** (3)