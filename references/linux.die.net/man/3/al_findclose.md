---
title: al_findclose(3) - Linux man page
source: "https://linux.die.net/man/3/al_findclose"
---

# al_findclose(3) - Linux man page

## Name

al_findclose - Closes a previously opened search with al_findfirst(). Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void al_findclose(struct al_ffblk *info);**

## Description

This closes a previously opened search with al_findfirst(). You need to call this on all successfully opened searches to avoid memory leaks in your program.

## See Also

***[al_findfirst](https://linux.die.net/man/3/al_findfirst)** (3)* , ***[al_findnext](https://linux.die.net/man/3/al_findnext)** (3)*

## Referenced By

**[for_each_file_ex](https://linux.die.net/man/3/for_each_file_ex)** (3)