---
title: lock_bitmap(3) - Linux man page
source: "https://linux.die.net/man/3/lock_bitmap"
---

# lock_bitmap(3) - Linux man page

## Name

lock_bitmap - Locks the memory used by a bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void lock_bitmap(BITMAP *bitmap);**

## Description

Under DOS, locks all the memory used by a bitmap. You don't normally need to call this function unless you are doing very weird things in your program.