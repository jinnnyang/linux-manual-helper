---
title: _ustrdup(3) - Linux man page
source: "https://linux.die.net/man/3/_ustrdup"
---

# _ustrdup(3) - Linux man page

## Name

_ustrdup - Duplicates a string with a custom memory allocator. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *_ustrdup(const char *src, void* (*malloc_func)(size_t))**

## Description

Does the same as ustrdup(), but allows the user to specify a custom memory allocator function.

## See Also

***[ustrdup](https://linux.die.net/man/3/ustrdup)** (3)* , ***[uconvert](https://linux.die.net/man/3/uconvert)** (3)* , ***[ustrsize](https://linux.die.net/man/3/ustrsize)** (3)* , ***[ustrsizez](https://linux.die.net/man/3/ustrsizez)** (3)*