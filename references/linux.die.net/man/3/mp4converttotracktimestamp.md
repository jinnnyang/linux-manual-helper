---
title: mp4converttotracktimestamp(3) - Linux man page
source: "https://linux.die.net/man/3/mp4converttotracktimestamp"
---

# mp4converttotracktimestamp(3) - Linux man page

## Name

**MP4ConvertToTrackTimestamp** - Convert a timestamp from a specified time scale to the track time scale.

## Syntax

#include <mp4.h>

MP4Timestamp **MP4ConvertToTrackTimestamp** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

u_int64_t *timestamp* ,

u_int32_t *oldTimeScale*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track from which the duration originates.

*timestamp*
: Specifies the timestamp that is to be converted.

*oldTimeScale*
: Specifies the time scale in ticks per second in which the timestamp is currently expressed.

## Return Values

Upon success, the timestamp in the track time scale units. Upon error, MP4_INVALID_TIMESTAMP.

## Description

**MP4ConvertToTrackTimestamp** converts a timestamp such as a sample start time from the specified time scale to the track time scale.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4convertfromtracktimestamp](https://linux.die.net/man/3/mp4convertfromtracktimestamp)** (3)*