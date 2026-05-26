---
title: "sdl_cdeject(3): Ejects CDROM - Linux man page"
source: "https://linux.die.net/man/3/sdl_cdeject"
---

# sdl_cdeject(3) - Linux man page

## Name

SDL_CDEject - Ejects a CDROM

## Synopsis

**#include "SDL.h"**

**int SDL_CDEject** ( **SDL_CD *cdrom** );

## Description

Ejects the given **cdrom** .

## Return Value

Returns **0** on success, or **-1** on an error.

## See Also

***SDL_CD***