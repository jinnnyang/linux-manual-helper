---
title: sdl_joystickupdate(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_joystickupdate"
---

# sdl_joystickupdate(3) - Linux man page

## Name

SDL_JoystickUpdate - Updates the state of all joysticks

## Synopsis

**#include "SDL.h"**

**void SDL_JoystickUpdate** ( **void** );

## Description

Updates the state(position, buttons, etc.) of all open joysticks. If joystick events have been enabled with ***SDL_JoystickEventState*** then this is called automatically in the event loop.

## See Also

***SDL_JoystickEventState***