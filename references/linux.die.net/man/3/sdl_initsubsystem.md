---
title: "sdl_initsubsystem(3): Initialize subsystems - Linux man page"
source: "https://linux.die.net/man/3/sdl_initsubsystem"
---

# sdl_initsubsystem(3) - Linux man page

## Name

SDL_InitSubSystem - Initialize subsystems

## Synopsis

**#include "SDL.h"**

**int SDL_InitSubSystem** ( **Uint32 flags** );

## Description

After SDL has been initialized with ***SDL_Init*** you may initialize uninitialized subsystems with **SDL_InitSubSystem** . The **flags** parameter is the same as that used in ***SDL_Init*** .

## Examples

```
CW/* Seperating Joystick and Video initialization. */
SDL_Init(SDL_INIT_VIDEO);
.
.
SDL_SetVideoMode(640, 480, 16, SDL_DOUBLEBUF|SDL_FULLSCREEN);
.
/* Do Some Video stuff */
.
.
/* Initialize the joystick subsystem */
SDL_InitSubSystem(SDL_INIT_JOYSTICK);
/* Do some stuff with video and joystick */
.
.
.
/* Shut them both down */
SDL_Quit();
```

## Return Value

Returns **-1** on an error or **0** on success.

## See Also

***SDL_Init*** , ***SDL_Quit*** , ***SDL_QuitSubSystem***