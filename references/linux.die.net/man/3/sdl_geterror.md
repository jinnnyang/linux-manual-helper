---
title: "sdl_geterror(3): SDL error string - Linux man page"
source: "https://linux.die.net/man/3/sdl_geterror"
---

# sdl_geterror(3) - Linux man page

## Name

SDL_GetError - Get SDL error string

## Synopsis

**#include "SDL/SDL.h"**

**char *** SDL_GetError( **void** );

## Description

**SDL_GetError** returns a NULL terminated string containing information about the last internal SDL error.

## Return Value

**SDL_GetError** returns a string containing the last error.