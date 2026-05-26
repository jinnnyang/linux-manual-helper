---
title: uint64_read_big(3) - Linux man page
source: "https://linux.die.net/man/3/uint64_read_big"
---

# uint64_read_big(3) - Linux man page

## Name

uint64_read_big - read an unsigned big-endian 64-bit integer

## Syntax

**#include <uint64.h>**

uint64 **uint64_read_big** (const char *s* [4]);

## Description

uint64 is a 64-bit unsigned integer type.

uint64_read_big portably reads a uint64 as stored on a big-endian architecture from *s* and returns it.

## See Also

***[uint64_unpack](https://linux.die.net/man/3/uint64_unpack)** (3)* , ***[uint64_unpack_big](https://linux.die.net/man/3/uint64_unpack_big)** (3)*