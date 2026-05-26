---
title: mp4setsessionsdp(3) - Linux man page
source: "https://linux.die.net/man/3/mp4setsessionsdp"
---

# mp4setsessionsdp(3) - Linux man page

## Name

**MP4SetSessionSdp** - Set the SDP session level description of the file

## Syntax

#include <mp4.h>

bool **MP4SetSessionSdp** (  
MP4FileHandle *hFile* ,

const char* sdpString

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

*sdpString*
: Specifies the new value of the session sdp string.

## Return Values

Upon success, *true (1)* . Upon an error, false (0).

## Description

**MP4SetSessionSdp** sets the SDP (IETF RFC 2327) session level fragment for the file. This is used by a streaming server to create a complete SDP description of the multimedia session represented by the file.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3) **[mp4getsessionsdp](https://linux.die.net/man/3/mp4getsessionsdp)** (3) **[mp4appendsessionsdp](https://linux.die.net/man/3/mp4appendsessionsdp)** (3)*