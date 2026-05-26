---
title: zlacgv(l) - Linux man page
source: "https://linux.die.net/man/l/zlacgv"
---

# zlacgv(l) - Linux man page

## Name

ZLACGV - conjugates a complex vector of length N

## Synopsis

SUBROUTINE ZLACGV(

N, X, INCX )

INTEGER

INCX, N

COMPLEX*16

X( * )

## Purpose

ZLACGV conjugates a complex vector of length N.

## Arguments

N (input) INTEGER

: The length of the vector X. N >= 0.

X (input/output) COMPLEX*16 array, dimension
: (1+(N-1)*abs(INCX)) On entry, the vector of length N to be conjugated. On exit, X is overwritten with **conjg** (X).

INCX (input) INTEGER
: The spacing between successive elements of X.