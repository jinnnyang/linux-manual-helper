---
title: mp4getverbosity(3) - Linux man page
source: "https://linux.die.net/man/3/mp4getverbosity"
---

# mp4getverbosity(3) - Linux man page

## Name

**MP4GetVerbosity** - Gets the current level of diagnostic information

## Syntax

#include <mp4.h>

u_int32_t **MP4GetVerbosity** (  
MP4FileHandle *hFile*

)

## Arguments

*hFile*
: Specifies the mp4 file to which the operation applies.

## Return Values

The current bitmask of flags for diagnostic information. See MP4SetVerbosity() for values.

## Description

**MP4GetVerbosity** returns the level of diagnostic information printed out by the library.

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3)*