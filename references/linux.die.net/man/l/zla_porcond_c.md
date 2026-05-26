---
title: zla_porcond_c(l) - Linux man page
source: "https://linux.die.net/man/l/zla_porcond_c"
---

# zla_porcond_c(l) - Linux man page

## Name

ZLA_PORCOND_C - DLA_PORCOND_C Compute the infinity norm condition number of **op** (A) * inv( **diag** (C)) where C is a DOUBLE PRECISION vector Arguments ========= C DOUBLE PRECISION vector

## Synopsis

DOUBLE PRECISION

FUNCTION ZLA_PORCOND_C( UPLO, N, A, LDA, AF, LDAF, C, CAPPLY, INFO, WORK, RWORK )

IMPLICIT

NONE

CHARACTER

UPLO

LOGICAL

CAPPLY

INTEGER

N, LDA, LDAF, INFO

COMPLEX*16

A( LDA, * ), AF( LDAF, * ), WORK( * )

DOUBLE

PRECISION C( * ), RWORK( * )

## Purpose

DLA_PORCOND_C Computes the infinity norm condition number of **op** (A) * inv( **diag** (C)) where C is a DOUBLE PRECISION vector WORK COMPLEX*16 workspace of size 2*N.  
RWORK DOUBLE PRECISION workspace of size 3*N.