---
title: "sla_gbrfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/sla_gbrfsx_extended"
---

# sla_gbrfsx_extended(l) - Linux man page

## Name

SLA_GBRFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE SLA_GBRFSX_EXTENDED(

PREC_TYPE, TRANS_TYPE, N, KL, KU, NRHS, AB, LDAB, AFB, LDAFB, IPIV, COLEQU, C, B, LDB, Y, LDY, BERR_OUT, N_NORMS, ERRS_N, ERRS_C, RES, AYB, DY, Y_TAIL, RCOND, ITHRESH, RTHRESH, DZ_UB, IGNORE_CWISE, INFO )
: 
  IMPLICIT

NONE

INTEGER

INFO, LDAB, LDAFB, LDB, LDY, N, KL, KU, NRHS, PREC_TYPE, TRANS_TYPE, N_NORMS, ITHRESH

LOGICAL

COLEQU, IGNORE_CWISE

REAL

RTHRESH, DZ_UB

INTEGER

IPIV( * )

REAL

AB( LDAB, * ), AFB( LDAFB, * ), B( LDB, * ), Y( LDY, * ), RES(*), DY(*), Y_TAIL(*)

REAL

C( * ), AYB(*), RCOND, BERR_OUT(*), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

SLA_GBRFSX_EXTENDED computes ... .

## Arguments