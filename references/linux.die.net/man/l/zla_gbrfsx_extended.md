---
title: "zla_gbrfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/zla_gbrfsx_extended"
---

# zla_gbrfsx_extended(l) - Linux man page

## Name

ZLA_GBRFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE ZLA_GBRFSX_EXTENDED(

PREC_TYPE, TRANS_TYPE, N, KL, KU, NRHS, AB, LDAB, AFB, LDAFB, IPIV, COLEQU, C, B, LDB, Y, LDY, BERR_OUT, N_NORMS, ERRS_N, ERRS_C, RES, AYB, DY, Y_TAIL, RCOND, ITHRESH, RTHRESH, DZ_UB, IGNORE_CWISE, INFO )
: 
  IMPLICIT

NONE

INTEGER

INFO, LDAB, LDAFB, LDB, LDY, N, KL, KU, NRHS, PREC_TYPE, TRANS_TYPE, N_NORMS, ITHRESH

LOGICAL

COLEQU, IGNORE_CWISE

DOUBLE

PRECISION RTHRESH, DZ_UB

INTEGER

IPIV( * )

COMPLEX*16

AB( LDAB, * ), AFB( LDAFB, * ), B( LDB, * ), Y( LDY, * ), RES( * ), DY( * ), Y_TAIL( * )

DOUBLE

PRECISION C( * ), AYB(*), RCOND, BERR_OUT( * ), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

ZLA_GBRFSX_EXTENDED computes ... .

## Arguments