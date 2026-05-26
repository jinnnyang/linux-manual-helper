---
title: "sscal(l): scales vector by constant - Linux man page"
source: "https://linux.die.net/man/l/sscal"
---

# sscal(l) - Linux man page

## Name

SSCAL - scales a vector by a constant

## Synopsis

SUBROUTINE SSCAL(N,SA,SX,INCX)

REAL

SA

INTEGER

INCX,N

REAL

SX(*)

## Purpose

scales a vector by a constant. uses unrolled loops for increment equal to 1.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)