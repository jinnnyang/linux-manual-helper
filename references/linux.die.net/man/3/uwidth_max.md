---
title: uwidth_max(3) - Linux man page
source: "https://linux.die.net/man/3/uwidth_max"
---

# uwidth_max(3) - Linux man page

## Name

uwidth_max - Number of bytes a character can occupy. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uwidth_max(int type);**

## Description

Low level helper function for working with Unicode text data. Returns the largest number of bytes that one character can occupy in the given encoding format. Pass U_CURRENT to represent the current format. Example:

```
char *temp_buffer = malloc(256 * uwidth_max(U_UTF8));
```

## See Also

***[uwidth](https://linux.die.net/man/3/uwidth)** (3)* , ***[ucwidth](https://linux.die.net/man/3/ucwidth)** (3)*