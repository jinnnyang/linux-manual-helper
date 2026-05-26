---
title: "sdl_getthreadid(3): SDL thread ID of SDL_Thread - Linux man page"
source: "https://linux.die.net/man/3/sdl_getthreadid"
---

# sdl_getthreadid(3) - Linux man page

## Name

SDL_GetThreadID - Get the SDL thread ID of a SDL_Thread

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**Uint32 SDL_GetThreadID** ( **SDL_Thread *thread** );

## Description

Returns the ID of a **SDL_Thread** created by *SDL_CreateThread* .

## See Also

*SDL_CreateThread*