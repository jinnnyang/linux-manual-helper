---
title: mp4settrackesconfiguration(3) - Linux man page
source: "https://linux.die.net/man/3/mp4settrackesconfiguration"
---

# mp4settrackesconfiguration(3) - Linux man page

## Name

**MP4SetTrackESConfiguration** - Set the elementary stream (ES) configuration of a track

## Syntax

#include <mp4.h>

bool **MP4SetTrackESConfiguration** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

const u_int8_t* *pConfig* ,

u_int32_t *configSize*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track to which the operation applies.

*pConfig*
: Specifies a pointer to the ES configuration information.

*configSize*
: Specifies the size of the ES configuration information.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4SetTrackESConfiguration** sets the elementary stream (ES) configuration of the specified track in the mp4 file. This information is codec specific and contains the configuration necessary for the given codec to decode the samples in the track.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3)*

## Referenced By

**[mp4addrtpesconfigurationpacket](https://linux.die.net/man/3/mp4addrtpesconfigurationpacket)** (3)