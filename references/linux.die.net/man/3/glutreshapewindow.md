---
title: glutreshapewindow(3) - Linux man page
source: "https://linux.die.net/man/3/glutreshapewindow"
---

# glutreshapewindow(3) - Linux man page

## Name

**glutReshapeWindow** - Request changing the size of the current window

## Library

OpenGLUT - window

## Synopsis

**#include <openglut.h>**

*void*

**glutReshapeWindow** ( *int width* , *int height* );

: 
  ## Parameters

*width* Requested width of the current window

*height* Requested height of the current window

## Description

The glutReshapeWindow() function adjusts the width and height of the current window , if it is an onscreen top-level or subwindow. Subwindows are typically resized and repositioned in response to window resize events.

The window system may delay or even alter your request. Use the glutReshapeFunc() callback registration for the window if you want

If you try to make a subwindow smaller than its parent, the parent will not grow to accomodate the child.

## Todo

Add support for offscreen windows.

## See Also

**[glutinit](https://linux.die.net/man/3/glutinit)** (3) **[glutinitwindowsize](https://linux.die.net/man/3/glutinitwindowsize)** (3) **[glutreshapefunc](https://linux.die.net/man/3/glutreshapefunc)** (3) **[glutcreatesubwindow](https://linux.die.net/man/3/glutcreatesubwindow)** (3)

BSD Epoch BSD

## Referenced By

**[glutfullscreen](https://linux.die.net/man/3/glutfullscreen)** (3)