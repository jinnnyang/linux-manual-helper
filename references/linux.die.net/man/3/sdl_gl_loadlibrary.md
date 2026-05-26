---
title: "sdl_gl_loadlibrary(3): Specify OpenGL library - Linux man page"
source: "https://linux.die.net/man/3/sdl_gl_loadlibrary"
---

# sdl_gl_loadlibrary(3) - Linux man page

## Name

SDL_GL_LoadLibrary - Specify an OpenGL library

## Synopsis

**#include "SDL.h"**

**int SDL_GL_LoadLibrary** ( **const char *path** );

## Description

If you wish, you may load the OpenGL library at runtime, this must be done before ***SDL_SetVideoMode*** is called. The **path** of the GL library is passed to **SDL_GL_LoadLibrary** and it returns **0** on success, or **-1** on an error. You must then use ***SDL_GL_GetProcAddress*** to retrieve function pointers to GL functions.

## See Also

***SDL_GL_GetProcAddress***