---
title: fade_in(3) - Linux man page
source: "https://linux.die.net/man/3/fade_in"
---

# fade_in(3) - Linux man page

## Name

fade_in - Gradually fades the palette from black. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void fade_in(const PALETTE p, int speed);**

## Description

Fades gradually from a black screen to the specified palette. The speed is from 1 (the slowest) up to 64 (instantaneous).

Note that this function will block your game while the fade is in effect, and it won't work right visually if you are not in an 8 bit color depth resolution.

## See Also

***[fade_out](https://linux.die.net/man/3/fade_out)** (3)* , ***[fade_from](https://linux.die.net/man/3/fade_from)** (3)* , ***[fade_interpolate](https://linux.die.net/man/3/fade_interpolate)** (3)* , ***[fade_in_range](https://linux.die.net/man/3/fade_in_range)** (3)*