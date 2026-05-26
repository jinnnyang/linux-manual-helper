---
title: "sdl_createmutex(3): Create mutex - Linux man page"
source: "https://linux.die.net/man/3/sdl_createmutex"
---

# sdl_createmutex(3) - Linux man page

## Name

SDL_CreateMutex - Create a mutex

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**SDL_mutex *** SDL_CreateMutex( **void** );

## Description

Create a new, unlocked mutex.

## Examples

```
CWSDL_mutex *mut;
mut=SDL_CreateMutex();
.
.
if(SDL_mutexP(mut)==-1){
  fprintf(stderr, "Couldn't lock mutex
");
  exit(-1);
}
.
/* Do stuff while mutex is locked */
.
.
if(SDL_mutexV(mut)==-1){
  fprintf(stderr, "Couldn't unlock mutex
");
  exit(-1);
}
SDL_DestroyMutex(mut);
```

## See Also

***SDL_mutexP*** , ***SDL_mutexV*** , ***SDL_DestroyMutex***