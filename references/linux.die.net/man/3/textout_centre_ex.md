---
title: textout_centre_ex(3) - Linux man page
source: "https://linux.die.net/man/3/textout_centre_ex"
---

# textout_centre_ex(3) - Linux man page

## Name

textout_centre_ex - Writes a centered string on a bitmap. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void textout_centre_ex(BITMAP *bmp, const FONT *f, const char *s, int x, y, int color, int bg);**

## Description

Like textout_ex(), but interprets the x coordinate as the centre rather than the left edge of the string. Example:

```
/* Important texts go in the middle. */
width = text_length("GAME OVER");
textout_centre_ex(screen, font, "GAME OVER",
                  SCREEN_W / 2, SCREEN_H / 2,
                  makecol(255, 0, 0), makecol(0, 0, 0));
```

## See Also

***[textout_ex](https://linux.die.net/man/3/textout_ex)** (3)* , ***[textprintf_centre_ex](https://linux.die.net/man/3/textprintf_centre_ex)** (3)*

## Referenced By

**[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[exconfig](https://linux.die.net/man/3/exconfig)** (3), **[exfont](https://linux.die.net/man/3/exfont)** (3), **[exhello](https://linux.die.net/man/3/exhello)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstars](https://linux.die.net/man/3/exstars)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[extruec](https://linux.die.net/man/3/extruec)** (3)