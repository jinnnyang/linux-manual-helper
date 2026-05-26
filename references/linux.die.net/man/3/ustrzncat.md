---
title: ustrzncat(3) - Linux man page
source: "https://linux.die.net/man/3/ustrzncat"
---

# ustrzncat(3) - Linux man page

## Name

ustrzncat - Concatenates a string to another one, specifying size. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *ustrzncat(char *dest, int size, const char *src, int n);**

## Description

This function is like ustrzcat() except that no more than 'n' characters from 'src' are appended to the end of 'dest'. If the terminating null character in 'src' is reached before 'n' characters have been written, the null character is copied, but no other characters are written. Note that 'dest' is guaranteed to be null-terminated.

## Return Value

The return value is the value of 'dest'.

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrzcat](https://linux.die.net/man/3/ustrzcat)** (3)* , ***[ustrncat](https://linux.die.net/man/3/ustrncat)** (3)*