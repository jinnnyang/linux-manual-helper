---
title: sdl_savebmp(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_savebmp"
---

# sdl_savebmp(3) - Linux man page

## Name

SDL_SaveBMP - Save an SDL_Surface as a Windows BMP file.

## Synopsis

**#include "SDL.h"**

**int SDL_SaveBMP** ( **SDL_Surface *surface, const char *file** );

## Description

Saves the **SDL_Surface surface** as a Windows BMP file named **file** .

## Return Value

Returns **0** if successful or **-1** if there was an error.

## See Also

***SDL_LoadBMP***