---
title: mp4gettrackvideotype(3) - Linux man page
source: "https://linux.die.net/man/3/mp4gettrackvideotype"
---

# mp4gettrackvideotype(3) - Linux man page

## Name

**MP4GetTrackVideoType** - Get the encoding type of a video track

## Syntax

#include <mp4.h>

u_int8_t **MP4GetTrackVideoType** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the track for which the video type is desired.

## Return Values

Upon success, the video type of the track. Upon error, MP4_INVALID_VIDEO_TYPE is returned.

## Description

**MP4GetTrackVideoType** returns the encoding type of the specified video track in the mp4 file.

Known video encoding types are:

MP4_MPEG1_VIDEO_TYPE  
MPEG-1 Video

MP4_MPEG2_SIMPLE_VIDEO_TYPE  
MPEG-2 Simple Profile Video

MP4_MPEG2_MAIN_VIDEO_TYPE  
MPEG-2 Main Profile Video (Broadcast/DVD)

MP4_MPEG2_SNR_VIDEO_TYPE  
MPEG-2 SNR Profile Video

MP4_MPEG2_SPATIAL_VIDEO_TYPE  
MPEG-2 Spatial Scalability Profile Video

MP4_MPEG2_HIGH_VIDEO_TYPE  
MPEG-2 High Profile Video (HDTV)

MP4_MPEG2_442_VIDEO_TYPE  
MPEG-2 442 Profile Video (Studio)

MP4_MPEG4_VIDEO_TYPE  
MPEG-4 Video

MP4_JPEG_VIDEO_TYPE  
JPEG stills or motion JPEG

MP4_PRIVATE_VIDEO_TYPE  
User private type

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4addvideotrack](https://linux.die.net/man/3/mp4addvideotrack)** (3)*