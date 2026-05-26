---
title: "sswap(l): interchanges two vectors - Linux man page"
source: "https://linux.die.net/man/l/sswap"
---

# sswap(l) - Linux man page

## Name

SSWAP - interchanges two vectors

## Synopsis

: 
  SUBROUTINE SSWAP(N,SX,INCX,SY,INCY)
  
  INTEGER

INCX,INCY,N

: 
  REAL

SX(*),SY(*)

## Purpose

interchanges two vectors. uses unrolled loops for increments equal to 1.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)