---
title: put_backslash(3) - Linux man page
source: "https://linux.die.net/man/3/put_backslash"
---

# put_backslash(3) - Linux man page

## Name

put_backslash - Puts a path separator at the end of a path if needed. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void put_backslash(char *filename);**

## Description

If the last character of the filename is not a '\', '/', '#' or a device separator (ie. ':' under DOS), this routine will concatenate either a '\' or '/' on to it (depending on the platform). Note: ignore the function name, it's out of date.

## See Also

***[get_extension](https://linux.die.net/man/3/get_extension)** (3)* , ***[get_filename](https://linux.die.net/man/3/get_filename)** (3)*