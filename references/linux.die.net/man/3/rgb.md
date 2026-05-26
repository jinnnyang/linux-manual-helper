---
title: rgb(3) - Linux man page
source: "https://linux.die.net/man/3/rgb"
---

# rgb(3) - Linux man page

## Name

RGB - Single palette entry. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**typedef struct RGB**

## Description

```
unsigned char r, g, b;
```

Palette entry. It contains an additional field for the purpose of padding but you should not usually care about it. Read chapter "Palette routines" for a description on how to obtain/use this structure.

## See Also

***[palette](https://linux.die.net/man/3/palette)** (3)* , ***[ex12bit](https://linux.die.net/man/3/ex12bit)** (3)* , ***[ex3d](https://linux.die.net/man/3/ex3d)** (3)* , ***[excolmap](https://linux.die.net/man/3/excolmap)** (3)* , ***[exconfig](https://linux.die.net/man/3/exconfig)** (3)* , ***[expal](https://linux.die.net/man/3/expal)** (3)* , ***[exrgbhsv](https://linux.die.net/man/3/exrgbhsv)** (3)* , ***[exscroll](https://linux.die.net/man/3/exscroll)** (3)* , ***[exshade](https://linux.die.net/man/3/exshade)** (3)* , ***[extrans](https://linux.die.net/man/3/extrans)** (3)* , ***[extruec](https://linux.die.net/man/3/extruec)** (3)*

## Referenced By

**[pal_size](https://linux.die.net/man/3/pal_size)** (3)