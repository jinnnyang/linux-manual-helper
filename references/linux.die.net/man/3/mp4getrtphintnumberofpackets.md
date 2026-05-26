---
title: mp4getrtphintnumberofpackets(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getrtphintnumberofpackets"
---

# mp4getrtphintnumberofpackets(3) - Linux man page

## Name

**MP4GetRtpHintNumberOfPackets** - Get the number of packets in an RTP hint

## Syntax

#include <mp4.h>

u_int16_t **MP4GetRtpHintNumberOfPackets** (  
MP4FileHandle *hFile* ,

MP4TrackId *hintTrackId*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*hintTrackId*
: Specifies the hint track to which the operation applies.

## Return Values

Upon success, the number of packets in the current RTP hint. Upon an error, 0.

## Description

**MP4GetRtpHintNumberOfPackets** returns the number of packets contained in the current RTP hint as established by a call to MP4ReadRtpHint().

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4readrtphint](https://linux.die.net/man/3/mp4readrtphint)** (3)*