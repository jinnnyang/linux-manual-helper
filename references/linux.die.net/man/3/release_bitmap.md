---
title: release_bitmap(3) - Linux man page
source: "https://linux.die.net/man/3/release_bitmap"
---

# release_bitmap(3) - Linux man page

## Name

release_bitmap - Releases a previously locked bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void release_bitmap(BITMAP *bmp);**

## Description

Releases a bitmap that was previously locked by calling acquire_bitmap(). If the bitmap was locked multiple times, you must release it the same number of times before it will truly be unlocked.

## See Also

***[acquire_bitmap](https://linux.die.net/man/3/acquire_bitmap)** (3)* , ***[acquire_screen](https://linux.die.net/man/3/acquire_screen)** (3)* , ***[release_screen](https://linux.die.net/man/3/release_screen)** (3)* , ***[ex3buf](https://linux.die.net/man/3/ex3buf)** (3)* , ***[exaccel](https://linux.die.net/man/3/exaccel)** (3)* , ***[expat](https://linux.die.net/man/3/expat)** (3)* , ***[exquat](https://linux.die.net/man/3/exquat)** (3)* , ***[exscroll](https://linux.die.net/man/3/exscroll)** (3)* , ***[exswitch](https://linux.die.net/man/3/exswitch)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*