---
title: "sdl_rect(3): Defines rectangular area - Linux man page"
source: "https://linux.die.net/man/3/sdl_rect"
---

# sdl_rect(3) - Linux man page

## Name

SDL_Rect - Defines a rectangular area

## Structure Definition

```
CWtypedef struct{
  Sint16 x, y;
  Uint16 w, h;
} SDL_Rect;
```

## Structure Data

**x, y**
: Position of the upper-left corner of the rectangle

**w, h**
: The width and height of the rectangle

## Description

A **SDL_Rect** defines a rectangular area of pixels. It is used by ***SDL_BlitSurface*** to define blitting regions and by several other video functions.

## See Also

***SDL_BlitSurface*** , ***SDL_UpdateRect***