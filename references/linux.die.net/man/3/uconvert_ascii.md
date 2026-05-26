---
title: uconvert_ascii(3) - Linux man page
source: "https://linux.die.net/man/3/uconvert_ascii"
---

# uconvert_ascii(3) - Linux man page

## Name

uconvert_ascii - Converts string from ASCII into the current format. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *uconvert_ascii(const char *s, char buf[]);**

## Description

Helper macro for converting strings from ASCII into the current encoding format. Expands to uconvert(s, U_ASCII, buf, U_CURRENT, sizeof(buf)).

## See Also

***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[exunicod](https://linux.die.net/man/3/exunicod)** (3)*