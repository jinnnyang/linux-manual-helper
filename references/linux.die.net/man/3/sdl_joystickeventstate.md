---
title: sdl_joystickeventstate(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_joystickeventstate"
---

# sdl_joystickeventstate(3) - Linux man page

## Name

SDL_JoystickEventState - Enable/disable joystick event polling

## Synopsis

**#include "SDL.h"**

**int SDL_JoystickEventState** ( **int state** );

## Description

This function is used to enable or disable joystick event processing. With joystick event processing disabled you will have to update joystick states with ***SDL_JoystickUpdate*** and read the joystick information manually. **state** is either **SDL_QUERY** , **SDL_ENABLE** or **SDL_IGNORE** .

> **Note:**
> 
> **Joystick event handling is prefered**

## Return Value

If **state** is **SDL_QUERY** then the current state is returned, otherwise the new processing **state** is returned.

## See Also

*SDL Joystick Functions* , ***SDL_JoystickUpdate*** , ***SDL_JoyAxisEvent*** , ***SDL_JoyBallEvent*** , ***SDL_JoyButtonEvent*** , ***SDL_JoyHatEvent***