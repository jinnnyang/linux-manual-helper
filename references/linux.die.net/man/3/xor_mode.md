---
title: xor_mode(3) - Linux man page
source: "https://linux.die.net/man/3/xor_mode"
---

# xor_mode(3) - Linux man page

## Name

xor_mode - Shortcut for toggling xor drawing mode on and off. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void xor_mode(int on);**

## Description

This is a shortcut for toggling xor drawing mode on and off. Calling xor_mode(TRUE) is equivalent to drawing_mode(DRAW_MODE_XOR, NULL, 0, 0). Calling xor_mode(FALSE) is equivalent to drawing_mode(DRAW_MODE_SOLID, NULL, 0, 0).

## See Also

***[drawing_mode](https://linux.die.net/man/3/drawing_mode)** (3)* , ***[exspline](https://linux.die.net/man/3/exspline)** (3)* , ***[exupdate](https://linux.die.net/man/3/exupdate)** (3)*