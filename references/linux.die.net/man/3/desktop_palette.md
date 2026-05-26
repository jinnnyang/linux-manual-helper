---
title: desktop_palette(3) - Linux man page
source: "https://linux.die.net/man/3/desktop_palette"
---

# desktop_palette(3) - Linux man page

## Name

desktop_palette - The palette used by the Atari ST low resolution desktop. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**extern PALETTE desktop_palette;**

## Description

The palette used by the Atari ST low resolution desktop. I'm not quite sure why this is still here, except that the grabber and test programs use it. It is probably the only Atari legacy code left in Allegro, and it would be a shame to remove it :-)

The contents of this palette are 16 colors repeated 16 times. Color entry zero is equal to color entry 16, which is equal to color entry 24, etc.

```
Index      Color       RGB values
  0     White          63  63  63
  1     Red            63   0   0
  2     Green           0  63   0
  3     Yellow         63  63   0
  4     Blue            0   0  63
  5     Pink           63   0  63
  6     Cyan            0  63  63
  7     Grey           16  16  16
  8     Light grey     31  31  31
  9     Light red      63  31  31
 10     Light green    31  63  31
 11     Light yellow   63  63  31
 12     Light blue     31  31  63
 13     Light pink     63  31  63
 14     Light cyan     31  63  63
 15     Black           0   0   0
```

## See Also

***[default_palette](https://linux.die.net/man/3/default_palette)** (3)* , ***[black_palette](https://linux.die.net/man/3/black_palette)** (3)*

## Referenced By

**[ex3buf](https://linux.die.net/man/3/ex3buf)** (3), **[ex3d](https://linux.die.net/man/3/ex3d)** (3), **[excamera](https://linux.die.net/man/3/excamera)** (3), **[excustom](https://linux.die.net/man/3/excustom)** (3), **[exdbuf](https://linux.die.net/man/3/exdbuf)** (3), **[exflip](https://linux.die.net/man/3/exflip)** (3), **[exfont](https://linux.die.net/man/3/exfont)** (3), **[exhello](https://linux.die.net/man/3/exhello)** (3), **[exkeys](https://linux.die.net/man/3/exkeys)** (3), **[exmem](https://linux.die.net/man/3/exmem)** (3), **[exmidi](https://linux.die.net/man/3/exmidi)** (3), **[exmouse](https://linux.die.net/man/3/exmouse)** (3), **[expat](https://linux.die.net/man/3/expat)** (3), **[exquat](https://linux.die.net/man/3/exquat)** (3), **[exsample](https://linux.die.net/man/3/exsample)** (3), **[exscn3d](https://linux.die.net/man/3/exscn3d)** (3), **[exscroll](https://linux.die.net/man/3/exscroll)** (3), **[exspline](https://linux.die.net/man/3/exspline)** (3), **[exstream](https://linux.die.net/man/3/exstream)** (3), **[exswitch](https://linux.die.net/man/3/exswitch)** (3), **[extimer](https://linux.die.net/man/3/extimer)** (3), **[exupdate](https://linux.die.net/man/3/exupdate)** (3), **[exzbuf](https://linux.die.net/man/3/exzbuf)** (3)