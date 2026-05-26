---
title: mp4gettrackedittotalduration(3) - Linux man page
source: "https://linux.die.net/man/3/mp4gettrackedittotalduration"
---

# mp4gettrackedittotalduration(3) - Linux man page

## Name

**MP4GetTrackEditTotalDuration** - Get the total duration of a sequence of track edit segments

## Syntax

#include <mp4.h>

MP4Duration **MP4GetTrackEditTotalDuration** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4EditId *editId* = MP4_INVALID_EDIT_ID

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track to which the operation applies.

*editId*
: Specifies the edit segment for which the total duration is desired. A value of MP4_INVALID_EDIT_ID specifies that all edit segments should be included.

## Return Values

The total duration of the edit segment sequence in track time scale units of the track in the mp4 file.

## Description

**MP4GetTrackEditTotalDuration** returns the total duration of the specified sequence of track edit segments from the first edit segment up to and including the specified edit segment. If the edit id value is MP4_INVALID_EDIT_ID, then the total duration of all of the edit segments is returned.

Caveat: The value is in units of the track time scale.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4gettrackeditduration](https://linux.die.net/man/3/mp4gettrackeditduration)** (3)*