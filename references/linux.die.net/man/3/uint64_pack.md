---
title: uint64_pack(3) - Linux man page
source: "https://linux.die.net/man/3/uint64_pack"
---

# uint64_pack(3) - Linux man page

## Name

uint64_pack - write an unsigned little-endian 64-bit integer

## Syntax

**#include <uint64.h>**

uint64 *u* ;

void **uint64_pack** (char *s* [4],uint64 *u* );

## Description

uint64 is a 64-bit unsigned integer type.

uint64_pack portably writes a uint64 *u* to *s* in little-endian byte order.

## See Also

***[uint64_unpack](https://linux.die.net/man/3/uint64_unpack)** (3)* , ***[uint64_pack_big](https://linux.die.net/man/3/uint64_pack_big)** (3)*