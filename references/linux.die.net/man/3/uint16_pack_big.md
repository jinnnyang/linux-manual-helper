---
title: uint16_pack_big(3) - Linux man page
source: "https://linux.die.net/man/3/uint16_pack_big"
---

# uint16_pack_big(3) - Linux man page

## Name

uint16_pack_big - write an unsigned big-endian 16-bit integer

## Syntax

**#include <uint16.h>**

uint16 *u* ;

void **uint16_pack_big** (char *s* [2],uint16 *u* );

## Description

uint16 is a 16-bit unsigned integer type, normally either unsigned int or unsigned long.

uint16_pack_big portably writes a uint16 *u* to *s* in big-endian (i.e. network) byte order.

## See Also

***[uint16_unpack_big](https://linux.die.net/man/3/uint16_unpack_big)** (3)* , ***[uint16_pack](https://linux.die.net/man/3/uint16_pack)** (3)*