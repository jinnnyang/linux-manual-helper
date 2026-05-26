---
title: clacgv(l) - Linux man page
source: "https://linux.die.net/man/l/clacgv"
---

# clacgv(l) - Linux man page

## Name

CLACGV - conjugates a complex vector of length N

## Synopsis

SUBROUTINE CLACGV(

N, X, INCX )

INTEGER

INCX, N

COMPLEX

X( * )

## Purpose

CLACGV conjugates a complex vector of length N.

## Arguments

N (input) INTEGER

: The length of the vector X. N >= 0.

X (input/output) COMPLEX array, dimension
: (1+(N-1)*abs(INCX)) On entry, the vector of length N to be conjugated. On exit, X is overwritten with **conjg** (X).

INCX (input) INTEGER
: The spacing between successive elements of X.