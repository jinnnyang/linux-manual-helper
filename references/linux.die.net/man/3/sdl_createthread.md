---
title: sdl_createthread(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_createthread"
---

# sdl_createthread(3) - Linux man page

## Name

SDL_CreateThread - Creates a new thread of execution that shares its parent's properties.

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**SDL_Thread *** SDL_CreateThread( **int (*fn)(void *), void *data** );

## Description

**SDL_CreateThread** creates a new thread of execution that shares all of its parent's global memory, signal handlers, file descriptors, etc, and runs the function **fn** passed the void pointer **data** The thread quits when this function returns.

## See Also

***SDL_KillThread***