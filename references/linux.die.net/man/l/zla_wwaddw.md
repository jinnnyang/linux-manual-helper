---
title: zla_wwaddw(l) - Linux man page
source: "https://linux.die.net/man/l/zla_wwaddw"
---

# zla_wwaddw(l) - Linux man page

## Name

ZLA_WWADDW - ZLA_WWADDW add a vector W into a doubled-single vector (X, Y)

## Synopsis

SUBROUTINE ZLA_WWADDW(

N, X, Y, W )

IMPLICIT

NONE

INTEGER

N

COMPLEX*16

X( * ), Y( * ), W( * )

## Purpose

ZLA_WWADDW adds a vector W into a doubled-single vector (X, Y). This works for all extant IBM's hex and binary floating point arithmetics, but not for decimal.

## Arguments

N (input) INTEGER

: The length of vectors X, Y, and W. X, Y (input/output) COMPLEX*16 array, length N The doubled-single accumulation vector.

W (input) COMPLEX*16 array, length N
: The vector to be added.