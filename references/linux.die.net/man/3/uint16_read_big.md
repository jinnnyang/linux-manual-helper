---
title: uint16_read_big(3) - Linux man page
source: "https://linux.die.net/man/3/uint16_read_big"
---

# uint16_read_big(3) - Linux man page

## Name

uint16_read_big - read an unsigned big-endian 16-bit integer

## Syntax

**#include <uint16.h>**

uint16 **uint16_read_big** (const char *s* [4]);

## Description

uint16 is a 16-bit unsigned integer type, normally either unsigned int or unsigned long.

uint16_read_big portably reads a uint16 as stored on a big-endian architecture from *s* and returns it.

## See Also

***[uint16_unpack](https://linux.die.net/man/3/uint16_unpack)** (3)* , ***[uint16_unpack_big](https://linux.die.net/man/3/uint16_unpack_big)** (3)*