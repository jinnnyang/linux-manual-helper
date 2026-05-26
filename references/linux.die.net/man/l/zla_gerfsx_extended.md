---
title: "zla_gerfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/zla_gerfsx_extended"
---

# zla_gerfsx_extended(l) - Linux man page

## Name

ZLA_GERFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE ZLA_GERFSX_EXTENDED(

PREC_TYPE, TRANS_TYPE, N, NRHS, A, LDA, AF, LDAF, IPIV, COLEQU, C, B, LDB, Y, LDY, BERR_OUT, N_NORMS, ERRS_N, ERRS_C, RES, AYB, DY, Y_TAIL, RCOND, ITHRESH, RTHRESH, DZ_UB, IGNORE_CWISE, INFO )
: 
  IMPLICIT

NONE

INTEGER

INFO, LDA, LDAF, LDB, LDY, N, NRHS, PREC_TYPE, TRANS_TYPE, N_NORMS

LOGICAL

COLEQU, IGNORE_CWISE

INTEGER

ITHRESH

DOUBLE

PRECISION RTHRESH, DZ_UB

INTEGER

IPIV( * )

COMPLEX*16

A( LDA, * ), AF( LDAF, * ), B( LDB, * ), Y( LDY, * ), RES( * ), DY( * ), Y_TAIL( * )

DOUBLE

PRECISION C( * ), AYB( * ), RCOND, BERR_OUT( * ), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

ZLA_GERFSX_EXTENDED computes ... .

## Arguments