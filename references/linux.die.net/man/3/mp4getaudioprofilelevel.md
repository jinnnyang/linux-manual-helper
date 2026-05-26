---
title: mp4getaudioprofilelevel(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getaudioprofilelevel"
---

# mp4getaudioprofilelevel(3) - Linux man page

## Name

**MP4GetAudioProfileLevel** - Gets the minimum MPEG-4 audio profile and level required to render the contents of the file

## Syntax

#include <mp4.h>

u_int8_t **MP4GetAudioProfileLevel** (  
MP4FileHandle *hFile*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

## Return Values

The current audio profile/level for the file. See MP4SetAudioProfileLevel() for known values.

## Description

**MP4GetAudioProfileLevel** returns the minumum profile/level of MPEG-4 audio support necessary to render the contents of the file.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4setaudioprofilelevel](https://linux.die.net/man/3/mp4setaudioprofilelevel)** (3)*