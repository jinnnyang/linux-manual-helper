---
title: flurry(1) - Linux man page
source: "https://linux.die.net/man/1/flurry"
---

# flurry(1) - Linux man page

## Name

flurry

## Synopsis

**flurry** [-display *host:display.screen* ] [-visual *visual* ] [-window] [-root] [-preset <arg>] [-fps]

## Description

This is a port of the OSX screensaver flurry.

## Options

**-visual** *visual*

: Specify which visual to use. Legal values are the name of a visual class, or the id number (decimal or hex) of a specific visual.

**-window**

Draw on a newly-created window. This is the default.

**-root**

Draw on the root window.
**-preset <arg>**
: 
  Select a preset (classic, fire, water, psychedelic, rgb, binary, random, insane)
  
  (Insane will never be selected at random, because it requires lots of CPU/GPU power)

**-fps | -no-fps**
: Whether to show a frames-per-second display at the bottom of the screen.

## Environment

**DISPLAY**

to get the default host and display number.
**XENVIRONMENT**
: to get the name of a resource file that overrides the global resources stored in the RESOURCE_MANAGER property.

## Authors

OSX screensaver by Calum Robinson <[calumr@mac.com](mailto:calumr@mac.com)>

[http://homepage.mac.com/calumr](http://homepage.mac.com/calumr)

xscreensaver port by Tobias Sargeant <[tobias.sargeant@bigpond.com](mailto:tobias.sargeant@bigpond.com)>

## Postcards

If you really like it, send me a postcard (after all, you're getting this for free!). Please check this address by downloading the latest version of Flurry just before you send me a postcard - I may have moved.

Calum Robinson  
133 Sydenham Avenue  
Belfast  
Northern Ireland  
BT4 2DQ

## See Also

**X** (1), **[xscreensaver](https://linux.die.net/man/1/xscreensaver)** (1)

## Copyright