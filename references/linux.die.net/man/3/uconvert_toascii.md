---
title: uconvert_toascii(3) - Linux man page
source: "https://linux.die.net/man/3/uconvert_toascii"
---

# uconvert_toascii(3) - Linux man page

## Name

uconvert_toascii - Converts strings from the current format into ASCII. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *uconvert_toascii(const char *s, char buf[]);**

## Description

Helper macro for converting strings from the current encoding format into ASCII. Expands to uconvert(s, U_CURRENT, buf, U_ASCII, sizeof(buf)).

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)*