---
title: mp4sethinttracksdp(3) - Linux man page
source: "https://linux.die.net/man/3/mp4sethinttracksdp"
---

# mp4sethinttracksdp(3) - Linux man page

## Name

**MP4SetHintTrackSdp** - Set the SDP media level description of the hint track

## Syntax

#include <mp4.h>

bool **MP4SetHintTrackSdp** (  
MP4FileHandle *hFile* ,

const char* sdpString

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*sdpString*
: Specifies the new value of the hint track sdp string.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4SetHintTrackSdp** sets the SDP (IETF RFC 2327) media level fragment for the hint track. This is used by a streaming server to create a complete SDP description of the multimedia session represented by the file.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4gethinttracksdp](https://linux.die.net/man/3/mp4gethinttracksdp)** (3) **[mp4appendhinttracksdp](https://linux.die.net/man/3/mp4appendhinttracksdp)** (3)*