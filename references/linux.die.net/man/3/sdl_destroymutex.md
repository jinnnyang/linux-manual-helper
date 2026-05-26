---
title: "sdl_destroymutex(3): Destroy mutex - Linux man page"
source: "https://linux.die.net/man/3/sdl_destroymutex"
---

# sdl_destroymutex(3) - Linux man page

## Name

SDL_DestroyMutex - Destroy a mutex

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**void SDL_DestroyMutex** ( **SDL_mutex *mutex** );

## Description

Destroy a previously *created* mutex.

## See Also

***SDL_CreateMutex***