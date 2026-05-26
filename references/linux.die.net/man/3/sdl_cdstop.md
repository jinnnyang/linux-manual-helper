---
title: "sdl_cdstop(3): Stops CDROM - Linux man page"
source: "https://linux.die.net/man/3/sdl_cdstop"
---

# sdl_cdstop(3) - Linux man page

## Name

SDL_CDStop - Stops a CDROM

## Synopsis

**#include "SDL.h"**

**int SDL_CDStop** ( **SDL_CD *cdrom** );

## Description

Stops play on the given **cdrom** .

## Return Value

Returns **0** on success, or **-1** on an error.

## See Also

***SDL_CDPlay*** ,