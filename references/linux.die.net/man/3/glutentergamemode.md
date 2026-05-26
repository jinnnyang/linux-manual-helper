---
title: "glutentergamemode(3): Enter game mode - Linux man page"
source: "https://linux.die.net/man/3/glutentergamemode"
---

# glutentergamemode(3) - Linux man page

## Name

**glutEnterGameMode** - Enter game mode

## Library

OpenGLUT - gamemode

## Synopsis

**#include <openglut.h>**

*int*

**glutEnterGameMode** ( *void* );

: 
  ## Description

Any combination of the following may apply:

- Resolution change, possibly to the requested resolution, possibly to a "nearest match". - Refresh frequency change. - A window with a drawable area equal to the requested screen resolution will be opened. - The mouse may be restricted to operate within your window.

## Caveats

Varies in behavior; X users can disable the resolution change by an OpenGLUT compile-time option.

## Todo

Documentation

OpenGLUT may be unable to restore the original settings (this has been observed on WIN32).

## See Also

**[glutgamemodestring](https://linux.die.net/man/3/glutgamemodestring)** (3) **glutEnterGameMode** (3) **[glutleavegamemode](https://linux.die.net/man/3/glutleavegamemode)** (3) **[glutgamemodeget](https://linux.die.net/man/3/glutgamemodeget)** (3)

BSD Epoch BSD