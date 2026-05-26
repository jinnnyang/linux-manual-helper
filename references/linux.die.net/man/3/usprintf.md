---
title: usprintf(3) - Linux man page
source: "https://linux.die.net/man/3/usprintf"
---

# usprintf(3) - Linux man page

## Name

usprintf - Writes formatted data into a buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int usprintf(char *buf, const char *format, ...);**

## Description

This function writes formatted data into the output buffer. A NULL character is written to mark the end of the string. You should try to avoid this function because it is very easy to overflow the destination buffer. Use uszprintf instead.

## Return Value

Returns the number of characters written, not including the terminating null character.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[uszprintf](https://linux.die.net/man/3/uszprintf)** (3)* , ***[uvsprintf](https://linux.die.net/man/3/uvsprintf)** (3)* , ***[exkeys](https://linux.die.net/man/3/exkeys)** (3)*