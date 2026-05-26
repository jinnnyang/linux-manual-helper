---
title: mp4addrtpesconfigurationpacket(3) - Linux man page
source: "https://linux.die.net/man/3/mp4addrtpesconfigurationpacket"
---

# mp4addrtpesconfigurationpacket(3) - Linux man page

## Name

**MP4AddRtpESConfigurationPacket** - Add ES configuration information to an RTP hint

## Syntax

#include <mp4.h>

bool **MP4AddRtpESConfigurationPacket** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId*

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the hint track to which the operation applies.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4AddRtpESConfigurationPacket** adds a packet to the current RTP hint that contains a copy of the elementary stream configuration information of the reference media track. Some RTP payloads require this information to be transmitted at the start of streaming or periodically during streaming.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4settrackesconfiguration](https://linux.die.net/man/3/mp4settrackesconfiguration)** (3)*