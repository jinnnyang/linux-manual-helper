---
title: "cswap(l): CSWAP interchange two vectors - Linux man page"
source: "https://linux.die.net/man/l/cswap"
---

# cswap(l) - Linux man page

## Name

CSWAP - CSWAP interchange two vectors

## Synopsis

: 
  SUBROUTINE CSWAP(N,CX,INCX,CY,INCY)
  
  INTEGER

INCX,INCY,N

: 
  COMPLEX

CX(*),CY(*)

## Purpose

CSWAP interchanges two vectors.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)