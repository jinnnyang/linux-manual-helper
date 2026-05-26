---
title: mp4settrackeditdwell(3) - Linux man page
source: "https://linux.die.net/man/3/mp4settrackeditdwell"
---

# mp4settrackeditdwell(3) - Linux man page

## Name

**MP4SetTrackEditDwell** - Set the dwell value of a track edit segment

## Syntax

#include <mp4.h>

bool **MP4SetTrackEditDwell** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4EditId *editId* ,

bool *dwell*

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track to which the operation applies.

*editId*
: Specifies the edit segment to which the operation applies. Caveat: the first edit has id 1 not 0.

*dwell*
: Species the new dwell value.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4SetTrackEditDwell** sets the dwell value of the specified edit segment from the specified track.

A value of *true (1)* indicates that during this edit segment the media will be paused; a value of false (0) indicates that during this edit segment the media will be played at its normal rate.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4gettrackeditdwell](https://linux.die.net/man/3/mp4gettrackeditdwell)** (3)*