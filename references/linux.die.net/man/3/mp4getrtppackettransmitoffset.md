---
title: mp4getrtppackettransmitoffset(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getrtppackettransmitoffset"
---

# mp4getrtppackettransmitoffset(3) - Linux man page

## Name

**MP4GetRtpPacketTransmitOffset** - Get the transmit offset of an RTP packet

## Syntax

#include <mp4.h>

int32_t **MP4GetRtpPacketTransmitOffset** (  
MP4FileHandle *hFile* ,

MP4TrackId *hintTrackId* ,

u_int16_t *packetIndex*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*hintTrackId*
: Specifies the hint track to which the operation applies.

*packetIndex*
: Specifies the packet to which the operation applies.

## Return Values

The transmit offset for the specified packet in the hint track timescale.

## Description

**MP4GetRtpPacketTransmitOffset** returns the transmit offset of an RTP packet. This offset may be set by some hinters to smooth out the packet transmission times and reduce network burstiness. A transmitter would need to apply this offset to the calculated transmission time based on the hint start time.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4addrtppacket](https://linux.die.net/man/3/mp4addrtppacket)** (3) **[mp4readrtppacket](https://linux.die.net/man/3/mp4readrtppacket)** (3)*