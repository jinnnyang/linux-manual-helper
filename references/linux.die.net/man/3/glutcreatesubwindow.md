---
title: "glutcreatesubwindow(3): Create subwindow - Linux man page"
source: "https://linux.die.net/man/3/glutcreatesubwindow"
---

# glutcreatesubwindow(3) - Linux man page

## Name

**glutCreateSubWindow** - Create a subwindow

## Library

OpenGLUT - window

## Synopsis

**#include <openglut.h>**

*int*

**glutCreateSubWindow** ( *int parentID* , *int x* , *int y* , *int w* , *int h* );

: 
  ## Parameters

*parentID* Parent window identifier

*x* Horizontal position of subwindow

*y* Vertical position of subwindow

*w* Width of subwindow

*h* Height of subwindow

## Description

In almost every regard that is important to you, a subwindow is like a top-level window. It has a window id; it has its own set of event callbacks; you can render to it; you are notified of its creation; ...

A subwindow lives inside of some other window (possibly a top-level window, possibly another subwindow). Because of this, it generally only interacts with other windows of your own creation, hence it is not subjected to a window manager. This is the primary source for its differences from a top-level window:

- There are no borders or decorations. - There is no title bar, hence no title. - Requests tend to be acted on a little more directly, without interference from a window manager. - The subwindow inherits the display mode of its parent.

Like a top-level window, you *must* register a display callback function if you wish to use glutMainloop().

A notable case where this function can fail is for offscreen windows. A coherent concept of a subwindow of an offscreen window would introduce more complication than is presently believed to be worthwhile. Attempting such a window presently just fails. Failure is denoted by a 0 window id being returned.

Subwindows can be very useful for partitioning a window into GUI elements: They have their own input callbacks, so you don't have to figure out which window an event is for. Graphics are clipped to the boundaries of your subwindows, so you do not need to worry much about where your drawing goes. Because windows and subwindows work almost identically from the perspective of a GLUT program, it is relatively easy to move a cluster of related controls into a separate top-level window---or, conversely, embed what was a top-level window inside of another window. OpenGLUT can also report some basic statistics about your (sub)window, relieving you of the duty of tracking all of that information for yourself.

## See Also

**[glutcreatewindow](https://linux.die.net/man/3/glutcreatewindow)** (3) **[glutdestroywindow](https://linux.die.net/man/3/glutdestroywindow)** (3) **[glutcreatemenuwindow](https://linux.die.net/man/3/glutcreatemenuwindow)** (3)

BSD Epoch BSD

## Referenced By

**[glutpositionwindow](https://linux.die.net/man/3/glutpositionwindow)** (3), **[glutpostwindowredisplay](https://linux.die.net/man/3/glutpostwindowredisplay)** (3), **[glutreshapewindow](https://linux.die.net/man/3/glutreshapewindow)** (3)