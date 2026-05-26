---
title: keypressed(3) - Linux man page
source: "https://linux.die.net/man/3/keypressed"
---

# keypressed(3) - Linux man page

## Name

keypressed - Tells if there are keypresses waiting in the input buffer. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**int keypressed();**

## Description

Returns TRUE if there are keypresses waiting in the input buffer. You can use this to see if the next call to readkey() is going to block or to simply wait for the user to press a key while you still update the screen possibly drawing some animation. Example:

```
while (!keypressed()) {
   /* Show cool animated logo. */
}
/* So he skipped our title screen. */
```

## See Also

***[install_keyboard](https://linux.die.net/man/3/install_keyboard)** (3)* , ***[readkey](https://linux.die.net/man/3/readkey)** (3)* , ***[ureadkey](https://linux.die.net/man/3/ureadkey)** (3)* , ***[clear_keybuf](https://linux.die.net/man/3/clear_keybuf)** (3)* , ***[simulate_keypress](https://linux.die.net/man/3/simulate_keypress)** (3)* , ***[simulate_ukeypress](https://linux.die.net/man/3/simulate_ukeypress)** (3)*

## Referenced By

**[ex12bit](https://linux.die.net/man/3/ex12bit)** (3), **[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[exaccel](https://linux.die.net/man/3/exaccel)** (3), **[exalpha](https://linux.die.net/man/3/exalpha)** (3), **[exblend](https://linux.die.net/man/3/exblend)** (3), **[excolmap](https://linux.die.net/man/3/excolmap)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflame](https://linux.die.net/man/3/exflame)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exjoy](https://linux.die.net/man/3/exjoy)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exlights](https://linux.die.net/man/3/exlights)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expal](https://linux.die.net/man/3/expal)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exscale](https://linux.die.net/man/3/exscale)** (3), **[exscroll](https://linux.die.net/man/3/exscroll)** (3), **[exshade](https://linux.die.net/man/3/exshade)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exsprite](https://linux.die.net/man/3/exsprite)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[extrans](https://linux.die.net/man/3/extrans)** (3), **[exunicod](https://linux.die.net/man/3/exunicod)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exxfade](https://linux.die.net/man/3/exxfade)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3), **[install_keyboard_hooks](https://linux.die.net/man/3/install_keyboard_hooks)** (3)