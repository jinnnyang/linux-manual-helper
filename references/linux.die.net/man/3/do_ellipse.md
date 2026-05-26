---
title: do_ellipse(3) - Linux man page
source: "https://linux.die.net/man/3/do_ellipse"
---

# do_ellipse(3) - Linux man page

## Name

do_ellipse - Calculates all the points in an ellipse. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**void do_ellipse(BITMAP *bmp, int x, int y, int rx, ry, int d, void (*proc)(BITMAP *bmp, int x, int y, int d));**

## Description

Calculates all the points in an ellipse around point (x, y) with radius rx and ry, calling the supplied function for each one. This will be passed a copy of the bmp parameter, the x and y position, and a copy of the d parameter, so it is suitable for use with putpixel(). Example:

```
void draw_explosion_ring(BITMAP *bmp, int x, int y, int d)
{
   ...
}

   do_ellipse(screen, SCREEN_W/2, SCREEN_H/2,
             SCREEN_H/16, SCREEN_H/32, flame_color,
             draw_explosion_ring);
```

## See Also

***[do_circle](https://linux.die.net/man/3/do_circle)** (3)* , ***[do_arc](https://linux.die.net/man/3/do_arc)** (3)* , ***[do_line](https://linux.die.net/man/3/do_line)** (3)* , ***[ellipse](https://linux.die.net/man/3/ellipse)** (3)* , ***[ellipsefill](https://linux.die.net/man/3/ellipsefill)** (3)*