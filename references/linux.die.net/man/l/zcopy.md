---
title: "zcopy(l): ZCOPY copie vector, x, to vector, y - Linux man page"
source: "https://linux.die.net/man/l/zcopy"
---

# zcopy(l) - Linux man page

## Name

ZCOPY - ZCOPY copie a vector, x, to a vector, y

## Synopsis

: 
  SUBROUTINE ZCOPY(N,ZX,INCX,ZY,INCY)
  
  INTEGER

INCX,INCY,N

: 
  DOUBLE

COMPLEX ZX(*),ZY(*)

## Purpose

ZCOPY copies a vector, x, to a vector, y.

## Further Details

jack dongarra, linpack, 4/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)