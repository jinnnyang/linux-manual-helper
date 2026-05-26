---
title: glutreshapefunc(3) - Linux man page
source: "https://linux.die.net/man/3/glutreshapefunc"
---

# glutreshapefunc(3) - Linux man page

## Name

**glutReshapeFunc** - Sets the Reshape callback for the current window.

## Library

OpenGLUT - windowcallback

## Synopsis

**#include <openglut.h>**

*void*

**glutReshapeFunc** ( *void( *callback )( int w* , *int h )* );

: 
  ## Parameters

*callback* Client function for reshape-window event.

## Description

This registers a function with OpenGLUT, which OpenGLUT will invoke whenever the window is reshaped or resized. Your callback is only invoked when the host window system has actually changed the window size.

The parameters to your callback are the new width and height for your window.

If you do not provide a reshape callback, OpenGLUT will simply call glViewport(0,0, **w, h).**

This callback is bound to the current window .

To ask OpenGLUT about the present dimensions of the current window , you can use glutGet().

## Caveats

Unlike other callbacks, GLUT has an *active* default behavior if you do not set this. (Most event types passively do nothing if you do not specify a callback to handle them.)

The reshape callback should always be called, if registered, when your window is first created.

## See Also

**[glutget](https://linux.die.net/man/3/glutget)** (3) **[glutreshapewindow](https://linux.die.net/man/3/glutreshapewindow)** (3)

BSD Epoch BSD

## Referenced By

**[glutinitwindowsize](https://linux.die.net/man/3/glutinitwindowsize)** (3), **[glutpositionwindow](https://linux.die.net/man/3/glutpositionwindow)** (3)