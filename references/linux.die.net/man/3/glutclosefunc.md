---
title: "glutclosefunc(3): Window destruction callback - Linux man page"
source: "https://linux.die.net/man/3/glutclosefunc"
---

# glutclosefunc(3) - Linux man page

## Name

**glutCloseFunc** - Window destruction callback.

## Library

OpenGLUT - windowcallback

## Synopsis

**#include <openglut.h>**

*void*

**glutCloseFunc** ( *void( *callback )( void )* );

: 
  ## Parameters

*callback* Client window destruction hook.

## Description

When a window is destroyed by user-action in traditional GLUT, the application terminates. In freeglut and OpenGLUT, the application can choose to persist and treat the window close event as a normal event. This callback is how that event is transmitted to the application.

This callback is bound to the current window .

## Caveats

This function is *exactly* the same as glutWMCloseFunc(), which has been deprecated. This function should be used instead.

## Todo

There needs to be some work to rationalize the behavior when a window is closed.

## See Also

**[glutdestroywindow](https://linux.die.net/man/3/glutdestroywindow)** (3)

BSD Epoch BSD

## Referenced By

**[glutmenudestroyfunc](https://linux.die.net/man/3/glutmenudestroyfunc)** (3), **[glutwmclosefunc](https://linux.die.net/man/3/glutwmclosefunc)** (3)