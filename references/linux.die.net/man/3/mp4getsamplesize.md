---
title: "mp4getsamplesize(3): size of track sample - Linux man page"
source: "https://linux.die.net/man/3/mp4getsamplesize"
---

# mp4getsamplesize(3) - Linux man page

## Name

**MP4GetSampleSize** - Get the size of a track sample

## Syntax

#include <mp4.h>

u_int32_t **MP4GetSampleSize** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4SampleId *sampleId*

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track to which the operation applies.

*sampleId*
: Specifies the sample to which the operation applies. Caveat: the first sample has id 1 not 0.

## Return Values

Upon success, the sample size in bytes. Upon an error, 0.

## Description

**MP4GetSampleSize** returns the size in bytes of the specified sample from the specified track.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3)*

## Referenced By

**[mp4gettrackmaxsamplesize](https://linux.die.net/man/3/mp4gettrackmaxsamplesize)** (3)