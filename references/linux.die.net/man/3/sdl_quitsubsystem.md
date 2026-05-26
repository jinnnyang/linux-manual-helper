---
title: "sdl_quitsubsystem(3): Shut down subsystem - Linux man page"
source: "https://linux.die.net/man/3/sdl_quitsubsystem"
---

# sdl_quitsubsystem(3) - Linux man page

## Name

SDL_QuitSubSystem - Shut down a subsystem

## Synopsis

**#include "SDL.h"**

**void SDL_QuitSubSystem** ( **Uint32 flags** );

## Description

**SDL_QuitSubSystem** allows you to shut down a subsystem that has been previously initialized by ***SDL_Init*** or ***SDL_InitSubSystem*** . The **flags** tells **SDL_QuitSubSystem** which subsystems to shut down, it uses the same values that are passed to ***SDL_Init*** .

## See Also

***SDL_Quit*** , ***SDL_Init*** , ***SDL_InitSubSystem***