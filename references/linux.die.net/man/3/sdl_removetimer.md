---
title: sdl_removetimer(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_removetimer"
---

# sdl_removetimer(3) - Linux man page

## Name

SDL_RemoveTimer - Remove a timer which was added with *SDL_AddTimer* .

## Synopsis

**#include "SDL.h"**

**SDL_bool SDL_RemoveTimer** ( **SDL_TimerID id** );

## Description

Removes a timer callback previously added with *SDL_AddTimer* .

## Return Value

Returns a boolean value indicating success.

## Examples

```
CWSDL_RemoveTimer(my_timer_id);
```

## See Also

***SDL_AddTimer***