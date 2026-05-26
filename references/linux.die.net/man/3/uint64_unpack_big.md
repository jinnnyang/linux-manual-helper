---
title: uint64_unpack_big(3) - Linux man page
source: "https://linux.die.net/man/3/uint64_unpack_big"
---

# uint64_unpack_big(3) - Linux man page

## Name

uint64_unpack_big - read an unsigned big-endian 64-bit integer

## Syntax

**#include <uint64.h>**

uint64 *u* ;

void **uint64_unpack_big** (const char *s* [4],uint64 * *u* );

## Description

uint64 is a 64-bit unsigned integer type.

uint64_unpack_big portably reads a uint64 as stored on a big-endian architecture (i.e. in network byte order) from *s* and writes it into *u* in the native byte order.

## See Also

***[uint64_pack_big](https://linux.die.net/man/3/uint64_pack_big)** (3)* , ***[uint64_unpack](https://linux.die.net/man/3/uint64_unpack)** (3)*

## Referenced By

**[uint64_read](https://linux.die.net/man/3/uint64_read)** (3), **[uint64_read_big](https://linux.die.net/man/3/uint64_read_big)** (3)