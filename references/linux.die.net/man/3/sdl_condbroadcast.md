---
title: sdl_condbroadcast(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_condbroadcast"
---

# sdl_condbroadcast(3) - Linux man page

## Name

SDL_CondBroadcast - Restart all threads waiting on a condition variable

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**int SDL_CondBroadcast** ( **SDL_cond *cond** );

## Description

Restarts all threads that are waiting on the condition variable, **cond** . Returns **0** on success, or **-1** on an error.

## See Also

***SDL_CondSignal*** , ***SDL_CondWait***