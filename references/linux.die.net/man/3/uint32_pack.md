---
title: uint32_pack(3) - Linux man page
source: "https://linux.die.net/man/3/uint32_pack"
---

# uint32_pack(3) - Linux man page

## Name

uint32_pack - write an unsigned little-endian 32-bit integer

## Syntax

**#include <uint32.h>**

uint32 *u* ;

void **uint32_pack** (char *s* [4],uint32 *u* );

## Description

uint32 is a 32-bit unsigned integer type, normally either unsigned int or unsigned long.

uint32_pack portably writes a uint32 *u* to *s* in little-endian byte order.

## See Also

***[uint32_unpack](https://linux.die.net/man/3/uint32_unpack)** (3)* , ***[uint32_pack_big](https://linux.die.net/man/3/uint32_pack_big)** (3)*