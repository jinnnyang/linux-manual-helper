---
title: "sdl_condwait(3): Wait on condition variable - Linux man page"
source: "https://linux.die.net/man/3/sdl_condwait"
---

# sdl_condwait(3) - Linux man page

## Name

SDL_CondWait - Wait on a condition variable

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**int SDL_CondWait** ( **SDL_cond *cond, SDL_mutex *mut** );

## Description

Wait on the condition variable **cond** and unlock the provided mutex. The mutex must the locked before entering this function. Returns **0** when it is signalled, or **-1** on an error.

## See Also

***SDL_CondWaitTimeout*** , ***SDL_CondSignal*** , ***SDL_mutexP***