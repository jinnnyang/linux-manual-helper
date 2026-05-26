---
title: "sdl_freesurface(3): Frees SDL_Surface - Linux man page"
source: "https://linux.die.net/man/3/sdl_freesurface"
---

# sdl_freesurface(3) - Linux man page

## Name

SDL_FreeSurface - Frees (deletes) a SDL_Surface

## Synopsis

**#include "SDL.h"**

**void SDL_FreeSurface** ( **SDL_Surface *surface** );

## Description

Frees the resources used by a previously created **SDL_Surface** . If the surface was created using *SDL_CreateRGBSurfaceFrom* then the pixel data is not freed.

## See Also

***SDL_CreateRGBSurface SDL_CreateRGBSurfaceFrom***