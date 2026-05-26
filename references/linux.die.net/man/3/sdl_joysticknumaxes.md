---
title: "sdl_joysticknumaxes(3): number of joystick axes - Linux man page"
source: "https://linux.die.net/man/3/sdl_joysticknumaxes"
---

# sdl_joysticknumaxes(3) - Linux man page

## Name

SDL_JoystickNumAxes - Get the number of joystick axes

## Synopsis

**#include "SDL.h"**

**int SDL_JoystickNumAxes** ( **SDL_Joystick *joystick** );

## Description

Return the number of axes available from a previously opened **SDL_Joystick** .

## Return Value

Number of axes.

## See Also

***SDL_JoystickGetAxis*** , ***SDL_JoystickOpen***