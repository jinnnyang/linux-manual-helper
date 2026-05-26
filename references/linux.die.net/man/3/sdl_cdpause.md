---
title: "sdl_cdpause(3): Pauses CDROM - Linux man page"
source: "https://linux.die.net/man/3/sdl_cdpause"
---

# sdl_cdpause(3) - Linux man page

## Name

SDL_CDPause - Pauses a CDROM

## Synopsis

**#include "SDL.h"**

**int SDL_CDPause** ( **SDL_CD *cdrom** );

## Description

Pauses play on the given **cdrom** .

## Return Value

Returns **0** on success, or **-1** on an error.

## See Also

***SDL_CDPlay*** , ***SDL_CDResume***