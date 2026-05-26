---
title: "glxinfo(1): GLX extension/OpenGL renderer - Linux man page"
source: "https://linux.die.net/man/1/glxinfo"
---

# glxinfo(1) - Linux man page

## Name

glxinfo - display info about a GLX extension and OpenGL renderer.

## Synopsis

**glxinfo** [-t] [-v] [-b] [-display *displayname* ]

## Description

*glxinfo* lists information about the GLX extension, OpenGL capable visuals, and the OpenGL renderer on an X server. The GLX and renderer info includes the version and extension attributes. The visual info lists the GLX visual attributes available for each OpenGL capable visual (e.g. whether the visual is double buffered, the component sizes, Z-buffering depth, etc).

Command line options include:

**-t**
: By default the visual info is presented in a concise 80 character wide tabular format. The -t option directs glxinfo to produce a wider, more readable tabular format.

**-v**
: Directs glxinfo to generate a verbose format output style for the visual list similar to the info of xdpyinfo.

**-b**
: Print the ID of the "best" visual on screen 0.

**-l**
: Print interesting OpenGL limits.

**-i**
: Use indirect rendering connection only.

**-display** *displayname*
: Specify the display to query.

## Environment

**DISPLAY**
: To get the default host, display number, and screen.

## See Also

***[xdpyinfo](https://linux.die.net/man/1/xdpyinfo)** (1)*

## Author

Brian Paul  
Modifications for Xorg added by Mark Paton

## Referenced By

**[glxgears](https://linux.die.net/man/1/glxgears)** (1), **[xdriinfo](https://linux.die.net/man/1/xdriinfo)** (1), **[xprop](https://linux.die.net/man/1/xprop)** (1), **[xscreensaver-gl-helper](https://linux.die.net/man/1/xscreensaver-gl-helper)** (1), **[xvinfo](https://linux.die.net/man/1/xvinfo)** (1), **[xwininfo](https://linux.die.net/man/1/xwininfo)** (1)