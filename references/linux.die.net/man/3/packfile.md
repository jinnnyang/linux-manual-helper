---
title: packfile(3) - Linux man page
source: "https://linux.die.net/man/3/packfile"
---

# packfile(3) - Linux man page

## Name

PACKFILE - Packfile structure, similar to the libc FILE structure. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct PACKFILE**

## Description

A packfile structure, similar to the libc FILE structure. Read chapter "File and compression routines" for a description on how to obtain/use this structure. Note that prior to version 4.1.18, some internal fields were accidentally documented - but PACKFILE should be treated as an opaque structure, just like the libc FILE type.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)* , ***[pack_fopen_vtable](https://linux.die.net/man/3/pack_fopen_vtable)** (3)* , ***[expackf](https://linux.die.net/man/3/expackf)** (3)*