---
title: sdl_destroysemaphore(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_destroysemaphore"
---

# sdl_destroysemaphore(3) - Linux man page

## Name

SDL_DestroySemaphore - Destroys a semaphore that was created by *SDL_CreateSemaphore* .

## Synopsis

**#include "SDL.h" #include "SDL_thread.h"**

**void SDL_DestroySemaphore** ( **SDL_sem *sem** );

## Description

**SDL_DestroySemaphore** destroys the semaphore pointed to by **sem** that was created by ***SDL_CreateSemaphore*** . It is not safe to destroy a semaphore if there are threads currently blocked waiting on it.

## Examples

```
CWif (my_sem != NULL) {
        SDL_DestroySemaphore(my_sem);
        my_sem = NULL;
}
```

## See Also

***SDL_CreateSemaphore*** , ***SDL_SemWait*** , ***SDL_SemTryWait*** , ***SDL_SemWaitTimeout*** , ***SDL_SemPost*** , ***SDL_SemValue***