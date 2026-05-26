---
title: sdl_condsignal(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_condsignal"
---

# sdl_condsignal(3) - Linux man page

## Name

SDL_CondSignal - Restart a thread wait on a condition variable

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**int SDL_CondSignal** ( **SDL_cond *cond** );

## Description

Restart one of the threads that are waiting on the condition variable, **cond** . Returns **0** on success of **-1** on an error.

## See Also

***SDL_CondWait*** , ***SDL_CondBroadcast***