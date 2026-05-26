---
title: "sdl_getaudiostatus(3): current audio state - Linux man page"
source: "https://linux.die.net/man/3/sdl_getaudiostatus"
---

# sdl_getaudiostatus(3) - Linux man page

## Name

SDL_GetAudioStatus - Get the current audio state

## Synopsis

**#include "SDL.h"**

**SDL_audiostatus** SDL_GetAudioStatus( **void** );

## Description

```
CWtypedef enum{
  SDL_AUDIO_STOPPED,
  SDL_AUDIO_PAUSED,
  SDL_AUDIO_PLAYING
} SDL_audiostatus;
```

Returns either **SDL_AUDIO_STOPPED** , **SDL_AUDIO_PAUSED** or **SDL_AUDIO_PLAYING** depending on the current audio state.

## See Also

***SDL_PauseAudio***