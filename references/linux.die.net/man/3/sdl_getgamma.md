---
title: "sdl_getgamma(3): Gets gamma of display - Linux man page"
source: "https://linux.die.net/man/3/sdl_getgamma"
---

# sdl_getgamma(3) - Linux man page

## Name

SDL_GetGamma - Gets the gamma of the display

## Synopsis

**#include "SDL.h"**

**int SDL_GetGamma** ( **float *red, float *green, float *blue** );

## Description

Gets the color gamma of the display. The gamma value for each color component will be place in the parameters **red** , **green** and **blue** . The values can range from 0.1 to 10.

> **Note:**
> 
> **This function currently only works on XFreee 4.0 and up.**

## **See Also**

***SDL_SetGamma*** , ***SDL_SetVideoMode***