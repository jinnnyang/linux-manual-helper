---
title: mp4gettrackvideowidth(3) - Linux man page
source: "https://linux.die.net/man/3/mp4gettrackvideowidth"
---

# mp4gettrackvideowidth(3) - Linux man page

## Name

**MP4GetTrackVideoWidth** - Get the video width in pixels of the specified video track

## Syntax

#include <mp4.h>

u_int16_t **MP4GetTrackVideoWidth** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track for which the video width is desired.

## Return Values

Upon success, the number of pixels of the video width in the track. Upon an error, 0.

## Description

**MP4GetTrackVideoWidth** returns the width of the video in pixels in the specified track in the mp4 file.

Caveat: Not all mp4 implementations set this value accurately. The mp4 specification states that the authoritative values are contained in the track ES configuration which is video encoding specific, and hence not interpretable by the mp4 library. If the value of 320 is returned, care should be taken to verify the accuracy of this value since this is the default value in the mp4 specification.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4gettrackvideoheight](https://linux.die.net/man/3/mp4gettrackvideoheight)** (3) **[mp4gettrackesconfiguration](https://linux.die.net/man/3/mp4gettrackesconfiguration)** (3)*