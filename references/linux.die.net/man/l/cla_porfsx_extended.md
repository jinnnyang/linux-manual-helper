---
title: "cla_porfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/cla_porfsx_extended"
---

# cla_porfsx_extended(l) - Linux man page

## Name

CLA_PORFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE CLA_PORFSX_EXTENDED(

PREC_TYPE, UPLO, N, NRHS, A, LDA, AF, LDAF, COLEQU, C, B, LDB, Y, LDY, BERR_OUT, N_NORMS, ERRS_N, ERRS_C, RES, AYB, DY, Y_TAIL, RCOND, ITHRESH, RTHRESH, DZ_UB, IGNORE_CWISE, INFO )
: 
  IMPLICIT

NONE

INTEGER

INFO, LDA, LDAF, LDB, LDY, N, NRHS, PREC_TYPE, N_NORMS, ITHRESH

CHARACTER

UPLO

LOGICAL

COLEQU, IGNORE_CWISE

REAL

RTHRESH, DZ_UB

COMPLEX

A( LDA, * ), AF( LDAF, * ), B( LDB, * ), Y( LDY, * ), RES( * ), DY( * ), Y_TAIL( * )

REAL

C( * ), AYB( * ), RCOND, BERR_OUT( * ), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

CLA_PORFSX_EXTENDED computes ... .

## Arguments