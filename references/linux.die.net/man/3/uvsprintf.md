---
title: uvsprintf(3) - Linux man page
source: "https://linux.die.net/man/3/uvsprintf"
---

# uvsprintf(3) - Linux man page

## Name

uvsprintf - Writes formatted data into a buffer, using variable arguments. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int uvsprintf(char *buf, const char *format, va_list args);**

## Description

This is like usprintf(), but you pass the variable argument list directly, instead of the arguments themselves. You can use this function to implement printf like functions, also called variadic functions. You should try to avoid this function because it is very easy to overflow the destination buffer. Use uvszprintf instead.

## Return Value

Returns the number of characters written, not including the terminating null character.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[usprintf](https://linux.die.net/man/3/usprintf)** (3)* , ***[uvszprintf](https://linux.die.net/man/3/uvszprintf)** (3)*