---
title: "dla_porfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/dla_porfsx_extended"
---

# dla_porfsx_extended(l) - Linux man page

## Name

DLA_PORFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE DLA_PORFSX_EXTENDED(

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

DOUBLE

PRECISION RTHRESH, DZ_UB

DOUBLE

PRECISION A( LDA, * ), AF( LDAF, * ), B( LDB, * ), Y( LDY, * ), RES( * ), DY( * ), Y_TAIL( * )

DOUBLE

PRECISION C( * ), AYB(*), RCOND, BERR_OUT( * ), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

DLA_PORFSX_EXTENDED computes ... .

## Arguments