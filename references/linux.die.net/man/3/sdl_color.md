---
title: sdl_color(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_color"
---

# sdl_color(3) - Linux man page

## Name

SDL_Color - Format independent color description

## Structure Definition

```
CWtypedef struct{
  Uint8 r;
  Uint8 g;
  Uint8 b;
  Uint8 unused;
} SDL_Color;
```

## Structure Data

**r**
: Red intensity

**g**
: Green intensity

**b**
: Blue intensity

**unused**
: Unused

## Description

**SDL_Color** describes a color in a format independent way. You can convert a **SDL_Color** to a pixel value for a certain pixel format using ***SDL_MapRGB*** .

## See Also

***SDL_PixelFormat*** , ***SDL_SetColors*** , ***SDL_Palette***