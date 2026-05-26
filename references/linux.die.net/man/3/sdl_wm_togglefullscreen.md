---
title: sdl_wm_togglefullscreen(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_wm_togglefullscreen"
---

# sdl_wm_togglefullscreen(3) - Linux man page

## Name

SDL_WM_ToggleFullScreen - Toggles fullscreen mode

## Synopsis

**#include "SDL.h"**

**int SDL_WM_ToggleFullScreen** ( **SDL_Surface *surface** );

## Description

Toggles the application between windowed and fullscreen mode, if supported. (X11 is the only target currently supported, BeOS support is experimental).

## Return Value

Returns **0** on failure or **1** on success.