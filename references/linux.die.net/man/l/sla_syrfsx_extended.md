---
title: "sla_syrfsx_extended(l): computes - Linux man page"
source: "https://linux.die.net/man/l/sla_syrfsx_extended"
---

# sla_syrfsx_extended(l) - Linux man page

## Name

SLA_SYRFSX_EXTENDED - computes ..

## Synopsis

SUBROUTINE SLA_SYRFSX_EXTENDED(

PREC_TYPE, UPLO, N, NRHS, A, LDA, AF, LDAF, IPIV, COLEQU, C, B, LDB, Y, LDY, BERR_OUT, N_NORMS, ERRS_N, ERRS_C, RES, AYB, DY, Y_TAIL, RCOND, ITHRESH, RTHRESH, DZ_UB, IGNORE_CWISE, INFO )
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

INTEGER

IPIV( * )

REAL

A( LDA, * ), AF( LDAF, * ), B( LDB, * ), Y( LDY, * ), RES( * ), DY( * ), Y_TAIL( * )

REAL

C( * ), AYB( * ), RCOND, BERR_OUT( * ), ERRS_N( NRHS, * ), ERRS_C( NRHS, * )

## Purpose

SLA_SYRFSX_EXTENDED computes ... .

## Arguments