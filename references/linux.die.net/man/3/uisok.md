---
title: uisok(3) - Linux man page
source: "https://linux.die.net/man/3/uisok"
---

# uisok(3) - Linux man page

## Name

uisok - Low level helper function for testing Unicode text data. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uisok(int c);**

## Description

Low level helper function for testing Unicode text data. Finds out if the character value 'c' can be encoded correctly in the current format, which can be useful if you are converting from Unicode to ASCII or another encoding format where the range of valid characters is limited.

## Return Value

Returns non-zero if the value can be correctly encoded, zero otherwise.

## See Also

***[ugetc](https://linux.die.net/man/3/ugetc)** (3)* , ***[ugetx](https://linux.die.net/man/3/ugetx)** (3)* , ***[usetc](https://linux.die.net/man/3/usetc)** (3)* , ***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[ucwidth](https://linux.die.net/man/3/ucwidth)** (3)*

## Referenced By

**[register_uformat](https://linux.die.net/man/3/register_uformat)** (3), **[set_uformat](https://linux.die.net/man/3/set_uformat)** (3), **[uisdigit](https://linux.die.net/man/3/uisdigit)** (3), **[uisspace](https://linux.die.net/man/3/uisspace)** (3), **[utolower](https://linux.die.net/man/3/utolower)** (3), **[utoupper](https://linux.die.net/man/3/utoupper)** (3)