---
title: "mp4readrtphint(3): Read RTP hint - Linux man page"
source: "https://linux.die.net/man/3/mp4readrtphint"
---

# mp4readrtphint(3) - Linux man page

## Name

**MP4ReadRtpHint** - Read an RTP hint

## Syntax

#include <mp4.h>

bool **MP4ReadRtpHint** (  
MP4FileHandle *hFile* ,

MP4TrackId *trackId* ,

MP4SampleId *sampleId* ,

u_int16_t* *pNumPackets* = NULL

);

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*trackId*
: Specifies the hint track to which the operation applies.

*sampleId*
: Specifies which hint sample is to be read. Caveat: the first sample has id 1 not 0.

*pNumPackets*
: Pointer to variable that will be hold the number of packets in the hint.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4ReadRtpHint** reads the specified hint sample from the specified hint track and enables subsequent calls to MP4ReadRtpPacket() to read the individual RTP packets associated with this hint. If desired, the number of RTP packets associated with this hint is returned.

Note that a hint track sample is just like any other track sample. I.e MP4ReadSample(), MP4GetSampleSize(), MP4GetSampleTime(), etc. are all valid. The RTP specific functions are provided to interpret the information contain in the hint track samples that give instructions on how to form the actual RTP packets.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4readrtppacket](https://linux.die.net/man/3/mp4readrtppacket)** (3)*

## Referenced By

**[mp4getrtphintnumberofpackets](https://linux.die.net/man/3/mp4getrtphintnumberofpackets)** (3)