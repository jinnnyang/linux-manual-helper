---
title: sdl_cdname(3) - Linux man page
source: "https://linux.die.net/man/3/sdl_cdname"
---

# sdl_cdname(3) - Linux man page

## Name

SDL_CDName - Returns a human-readable, system-dependent identifier for the CD-ROM.

## Synopsis

**#include "SDL.h"**

**const char *** SDL_CDName( **int drive** );

## Description

Returns a human-readable, system-dependent identifier for the CD-ROM. **drive** is the index of the drive. Drive indices start to 0 and end at **SDL_CDNumDrives()** -1.

## Examples

: "/dev/cdrom"
: "E:"
: "/dev/disk/ide/1/master"

## See Also

***SDL_CDNumDrives***