---
title: uint16_unpack_big(3) - Linux man page
source: "https://linux.die.net/man/3/uint16_unpack_big"
---

# uint16_unpack_big(3) - Linux man page

## Name

uint16_unpack_big - read an unsigned big-endian 16-bit integer

## Syntax

**#include <uint16.h>**

uint16 *u* ;

void **uint16_unpack_big** (const char *s* [2],uint16 * *u* );

## Description

uint16 is a 16-bit unsigned integer type, normally either unsigned int or unsigned long.

uint16_unpack_big portably reads a uint16 as stored on a big-endian architecture (i.e. in network byte order) from *s* and writes it into *u* in the native byte order.

## See Also

***[uint16_pack_big](https://linux.die.net/man/3/uint16_pack_big)** (3)* , ***[uint16_unpack](https://linux.die.net/man/3/uint16_unpack)** (3)*

## Referenced By

**[uint16_read](https://linux.die.net/man/3/uint16_read)** (3), **[uint16_read_big](https://linux.die.net/man/3/uint16_read_big)** (3)