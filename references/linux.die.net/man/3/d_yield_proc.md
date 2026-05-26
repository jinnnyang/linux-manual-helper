---
title: d_yield_proc(3) - Linux man page
source: "https://linux.die.net/man/3/d_yield_proc"
---

# d_yield_proc(3) - Linux man page

## Name

d_yield_proc - Invisible dialog procedure that yields CPU timeslices. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int d_yield_proc(int msg, DIALOG *d, int c);**

## Description

An invisible helper object that yields timeslices for the scheduler (if the system supports it) when the GUI has nothing to do but waiting for user actions. You should put one instance of this object in each dialog array because it may be needed on systems with an unusual scheduling algorithm (for instance QNX) in order to make the GUI fully responsive.

## See Also

***[rest](https://linux.die.net/man/3/rest)** (3)* , ***[exgui](https://linux.die.net/man/3/exgui)** (3)*