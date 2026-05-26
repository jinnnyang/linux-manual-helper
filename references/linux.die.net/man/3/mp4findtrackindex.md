---
title: "mp4findtrackindex(3): Find track index - Linux man page"
source: "https://linux.die.net/man/3/mp4findtrackindex"
---

# mp4findtrackindex(3) - Linux man page

## Name

**MP4FindTrackIndex** - Find a track index

## Syntax

#include <mp4.h>

u_int16_t **MP4FindTrackIndex** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track for which the index is desired.

## Return Values

Upon success, the track index of the specified track. Upon an error, 0xFFFF.

## Description

**MP4FindTrackIndex** gets the index of the track with the specified track id.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4findtrackid](https://linux.die.net/man/3/mp4findtrackid)** (3)*