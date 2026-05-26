---
title: "mp4settimescale(3): Set time scale of movie - Linux man page"
source: "https://linux.die.net/man/3/mp4settimescale"
---

# mp4settimescale(3) - Linux man page

## Name

**MP4SetTimeScale** - Set the time scale of the movie (file)

## Syntax

#include <mp4.h>

bool **MP4SetTimeScale** (  
MP4FileHandle *hFile* ,

u_int32_t timeScale

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*timeScale*
: Specifies the desired time scale for the movie.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4SetTimeScale** sets the time scale of the mp4 file. The time scale is in the number of clock ticks per second. Caveat: tracks may use the same time scale as the movie or may use their own time scale.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4gettimescale](https://linux.die.net/man/3/mp4gettimescale)** (3) **[mp4settracktimescale](https://linux.die.net/man/3/mp4settracktimescale)** (3)*