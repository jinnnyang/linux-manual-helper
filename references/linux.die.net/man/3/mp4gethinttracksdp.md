---
title: mp4gethinttracksdp(3) - Linux man page
source: "https://linux.die.net/man/3/mp4gethinttracksdp"
---

# mp4gethinttracksdp(3) - Linux man page

## Name

**MP4GetHintTrackSdp** - Get the SDP media level description associated with a hint track

## Syntax

#include <mp4.h>

const char* **MP4GetHintTrackSdp** (  
MP4FileHandle *hFile* ,

MP4TrackId *hintTrackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the hint track to which the operation applies.

## Return Values

The SDP media level description fragment associated with the hint track.

## Description

**MP4GetHintTrackSdp** returns the SDP (IETF RFC 2327) media level fragment associated with the hint track. This is used by a streaming server to create a complete SDP description of the multimedia session represented by the file.

The mp4broadcaster test program provided with the MP4 library gives an example of using this call to create the complete SDP description.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4sethinttracksdp](https://linux.die.net/man/3/mp4sethinttracksdp)** (3) **[mp4appendhinttracksdp](https://linux.die.net/man/3/mp4appendhinttracksdp)** (3) **[mp4getsessionsdp](https://linux.die.net/man/3/mp4getsessionsdp)** (3)*