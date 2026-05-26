---
title: mp4convertfromtrackduration(3) - Linux man page
source: "https://linux.die.net/man/3/mp4convertfromtrackduration"
---

# mp4convertfromtrackduration(3) - Linux man page

## Name

**MP4ConvertFromTrackDuration** - Convert a duration from the track time scale to a specified time scale.

## Syntax

#include <mp4.h>

u_int64_t **MP4ConvertFromTrackDuration** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4Duration *duration* ,

u_int32_t *newTimeScale*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track from which the duration originates.

*duration*
: Specifies the duration that is to be converted.

*newTimeScale*
: Specifies the new time scale in ticks per second to which the duration should be converted.

## Return Values

Upon success, the duration in the new time scale units. Upon error, 0.

## Description

**MP4ConvertFromTrackDuration** converts a duration such as a sample duration from the track time scale to another specified time scale. This can be used by a player application to map all track samples to a common time scale.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4getsampleduration](https://linux.die.net/man/3/mp4getsampleduration)** (3) **[mp4converttotrackduration](https://linux.die.net/man/3/mp4converttotrackduration)** (3)*

## Referenced By

**[mp4getsamplerenderingoffset](https://linux.die.net/man/3/mp4getsamplerenderingoffset)** (3), **[mp4getsampletime](https://linux.die.net/man/3/mp4getsampletime)** (3)