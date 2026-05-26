---
title: clear_keybuf(3) - Linux man page
source: "https://linux.die.net/man/3/clear_keybuf"
---

# clear_keybuf(3) - Linux man page

## Name

clear_keybuf - Clears the keyboard buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void clear_keybuf();**

## Description

Empties the keyboard buffer. Usually you want to use this in your program before reading keys to avoid previously buffered keys to be returned by calls to readkey() or ureadkey().

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[keypressed](https://linux.die.net/man/3/keypressed)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[ureadkey](https://linux.die.net/man/3/ureadkey)** (3)*

## Referenced By

**[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflame](https://linux.die.net/man/3/exflame)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exscroll](https://linux.die.net/man/3/exscroll)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3)