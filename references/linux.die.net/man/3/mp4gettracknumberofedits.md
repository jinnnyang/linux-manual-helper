---
title: mp4gettracknumberofedits(3) - Linux man page
source: "https://linux.die.net/man/3/mp4gettracknumberofedits"
---

# mp4gettracknumberofedits(3) - Linux man page

## Name

**MP4GetTrackNumberOfEdits** - Get the number of edit segments for a track

## Syntax

#include <mp4.h>

u_int32_t **MP4GetTrackNumberOfEdits** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track for which the number of edit segments is desired.

## Return Values

Upon success, the number of edit segments for the track. Upon an error, 0.

## Description

**MP4GetTrackNumberOfEdits** returns the number of edit segments in the specified track in the mp4 file. Edit id's are the consecutive sequence of numbers from 1 to the total number of edit segments, i.e. 1-based indexing, not 0-based indexing.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4addtrackedit](https://linux.die.net/man/3/mp4addtrackedit)** (3) **[mp4deletetrackedit](https://linux.die.net/man/3/mp4deletetrackedit)** (3)*