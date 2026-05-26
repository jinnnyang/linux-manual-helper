---
title: "sdl_cdresume(3): Resumes CDROM - Linux man page"
source: "https://linux.die.net/man/3/sdl_cdresume"
---

# sdl_cdresume(3) - Linux man page

## Name

SDL_CDResume - Resumes a CDROM

## Synopsis

**#include "SDL.h"**

**int SDL_CDResume** ( **SDL_CD *cdrom** );

## Description

Resumes play on the given **cdrom** .

## Return Value

Returns **0** on success, or **-1** on an error.

## See Also

***SDL_CDPlay*** , ***SDL_CDPause***