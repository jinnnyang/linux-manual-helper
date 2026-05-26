---
title: fade_interpolate(3) - Linux man page
source: "https://linux.die.net/man/3/fade_interpolate"
---

# fade_interpolate(3) - Linux man page

## Name

fade_interpolate - Calculates a new palette interpolated between two others. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void fade_interpolate(const PALETTE source, const PALETTE dest, PALETTE output, int pos, int from, int to);**

## Description

Calculates a temporary palette part way between source and dest, returning it in the output parameter. The position between the two extremes is specified by the pos value: 0 returns an exact copy of source, 64 returns dest, 32 returns a palette half way between the two, etc. This routine only affects colors between from and to (inclusive: pass 0 and 255 to interpolate the entire palette).

## See Also

***[fade_in](https://linux.die.net/man/3/fade_in)** (3)* , ***[fade_out](https://linux.die.net/man/3/fade_out)** (3)* , ***[fade_from](https://linux.die.net/man/3/fade_from)** (3)*