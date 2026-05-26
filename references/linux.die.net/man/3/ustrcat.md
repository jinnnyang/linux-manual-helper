---
title: ustrcat(3) - Linux man page
source: "https://linux.die.net/man/3/ustrcat"
---

# ustrcat(3) - Linux man page

## Name

ustrcat - Concatenates a string to another one. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrcat(char *dest, const char *src);**

## Description

This function concatenates 'src' to the end of 'dest''. You should try to avoid this function because it is very easy to overflow the destination buffer, use ustrzcat instead.

## Return Value

Returns the value of 'dest'.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrzcat](https://linux.die.net/man/3/ustrzcat)** (3)* , ***[ustrncat](https://linux.die.net/man/3/ustrncat)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)*