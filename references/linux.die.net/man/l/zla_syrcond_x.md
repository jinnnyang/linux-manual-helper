---
title: zla_syrcond_x(l) - Linux man page
source: "https://linux.die.net/man/l/zla_syrcond_x"
---

# zla_syrcond_x(l) - Linux man page

## Name

ZLA_SYRCOND_X - ZLA_SYRCOND_X Compute the infinity norm condition number of **op** (A) * **diag** (X) where X is a COMPLEX*16 vector

## Synopsis

DOUBLE PRECISION

FUNCTION ZLA_SYRCOND_X( UPLO, N, A, LDA, AF, LDAF, IPIV, X, INFO, WORK, RWORK )

IMPLICIT

NONE

CHARACTER

UPLO

INTEGER

N, LDA, LDAF, INFO

INTEGER

IPIV( * )

COMPLEX*16

A( LDA, * ), AF( LDAF, * ), WORK( * ), X( * )

DOUBLE

PRECISION RWORK( * )

## Purpose

ZLA_SYRCOND_X Computes the infinity norm condition number of **op** (A) * **diag** (X) where X is a COMPLEX*16 vector.

## Arguments

C COMPLEX*16 vector.

WORK COMPLEX*16 workspace of size 2*N.
: RWORK DOUBLE PRECISION workspace of size 3*N.