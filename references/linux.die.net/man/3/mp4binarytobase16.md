---
title: mp4binarytobase16(3) - Linux man page
source: "https://linux.die.net/man/3/mp4binarytobase16"
---

# mp4binarytobase16(3) - Linux man page

## Name

**MP4BinaryToBase16** - Convert binary data to a base 16 string

## Syntax

#include <mp4.h>

char* **MP4BinaryToBase16** (  
const u_int8_t* *pData* ,

u_int32_t *dataSize*

)

## Arguments

*pData*
: Specifies the pointer to the binary data.

*dataSize*
: Specifies the size in bytes of the binary data.

## Return Values

Upon success, a null terminated string representing the data in base 16. Upon error, NULL.

## Description

**MP4BinaryToBase16** converts binary data to a base 16 string. This encoding maps groups of 4 bits into the character set [0-9a-f]. The string is in malloc'd memory, so the caller is responsible for free'ing the memory.

This utility is useful for generating the SDP descriptions for some RTP payloads.

Example: 0x12, 0xAB -> "12ab"

## See Also

***[mp4](https://linux.die.net/man/3/mp4)** (3)*