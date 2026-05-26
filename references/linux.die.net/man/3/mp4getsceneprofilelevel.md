---
title: mp4getsceneprofilelevel(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getsceneprofilelevel"
---

# mp4getsceneprofilelevel(3) - Linux man page

## Name

**MP4GetSceneProfileLevel** - Gets the minimum MPEG-4 scene graph profile and level required to render the contents of the file

## Syntax

#include <mp4.h>

u_int8_t **MP4GetSceneProfileLevel** (  
MP4FileHandle *hFile*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

## Return Values

The current scene graph profile/level for the file. See MP4SetSceneProfileLevel() for known values.

## Description

**MP4GetSceneProfileLevel** returns the minumum profile/level of MPEG-4 scene graph support necessary to render the contents of the file.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4setsceneprofilelevel](https://linux.die.net/man/3/mp4setsceneprofilelevel)** (3)*