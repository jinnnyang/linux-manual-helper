---
title: mp4deletetrackedit(3) - Linux man page
source: "https://linux.die.net/man/3/mp4deletetrackedit"
---

# mp4deletetrackedit(3) - Linux man page

## Name

**MP4DeleteTrackEdit** - Delete a track edit segment

## Syntax

#include <mp4.h>

bool **MP4DeleteTrackEdit** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4EditId *editId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track to which the operation applies.

*editId*
: Specifies the edit segment to be deleted.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4DeleteTrackEdit** deletes the specified track edit segment. Note that since editId's form a sequence, deleting an editId will cause all edit segments with editId's greater than the deleted one to be reassigned to their editId minus one.

Deleting an edit segment does not delete any media samples.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4addtrackedit](https://linux.die.net/man/3/mp4addtrackedit)** (3)*

## Referenced By

**[mp4gettracknumberofedits](https://linux.die.net/man/3/mp4gettracknumberofedits)** (3)