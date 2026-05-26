---
title: clarscl2(l) - Linux man page
source: "https://linux.die.net/man/l/clarscl2"
---

# clarscl2(l) - Linux man page

## Name

CLARSCL2 - performs a reciprocal diagonal scaling on an vector

## Synopsis

SUBROUTINE CLARSCL2

( M, N, D, X, LDX )

IMPLICIT

NONE

INTEGER

M, N, LDX

COMPLEX

X( LDX, * )

REAL

D( * )

## Purpose

CLARSCL2 performs a reciprocal diagonal scaling on an vector: x <-- **inv** (D) * x  
where the diagonal matrix D is stored as a vector.  
Eventually to be replaced by BLAS_sge_diag_scale in the new BLAS standard.

## Arguments

The size of the vectors X and D.

D (input) REAL array, length N
: Diagonal matrix D, stored as a vector of length N. X (input/output) COMPLEX array, length N On entry, the vector X to be scaled by D. On exit, the scaled vector.