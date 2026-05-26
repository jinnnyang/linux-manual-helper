---
title: mp4getgraphicsprofilelevel(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getgraphicsprofilelevel"
---

# mp4getgraphicsprofilelevel(3) - Linux man page

## Name

**MP4GetGraphicsProfileLevel** - Gets the minimum MPEG-4 graphics profile and level required to render the contents of the file

## Syntax

#include <mp4.h>

u_int8_t **MP4GetGraphicsProfileLevel** (  
MP4FileHandle *hFile*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

## Return Values

The current graphics profile/level for the file. See MP4SetGraphicsProfileLevel() for known values.

## Description

**MP4GetGraphicsProfileLevel** returns the minumum profile/level of MPEG-4 graphics support necessary to render the contents of the file.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4setgraphicsprofilelevel](https://linux.die.net/man/3/mp4setgraphicsprofilelevel)** (3)*