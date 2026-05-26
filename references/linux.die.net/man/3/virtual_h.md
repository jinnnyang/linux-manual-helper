---
title: virtual_h(3) - Linux man page
source: "https://linux.die.net/man/3/virtual_h"
---

# virtual_h(3) - Linux man page

## Name

VIRTUAL_W, VIRTUAL_H - Global define to obtain the virtual size of the screen. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**#define VIRTUAL_W;**

**#define VIRTUAL_H;**

## Description

Global defines that return the width and height of the virtual screen, or zero if the screen has not been initialised yet. Example:

```
char buf[100];
...
uszprintf(buf, sizeof(buf),
          "The virtual screen size is %d x %d pixels",
          SCREEN_W, SCREEN_H);
```

## See Also

***[screen](https://linux.die.net/man/3/screen)** (3)* , ***[set_gfx_mode](https://linux.die.net/man/3/set_gfx_mode)** (3)* , ***[screen_w](https://linux.die.net/man/3/screen_w)** (3)* , ***[screen_h](https://linux.die.net/man/3/screen_h)** (3)*