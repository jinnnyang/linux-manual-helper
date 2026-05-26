---
title: "dcopy(l): DCOPY copie vector, x, to vector, y - Linux man page"
source: "https://linux.die.net/man/l/dcopy"
---

# dcopy(l) - Linux man page

## Name

DCOPY - DCOPY copie a vector, x, to a vector, y

## Synopsis

: 
  SUBROUTINE DCOPY(N,DX,INCX,DY,INCY)
  
  INTEGER

INCX,INCY,N

: 
  DOUBLE

PRECISION DX(*),DY(*)

## Purpose

DCOPY copies a vector, x, to a vector, y. uses unrolled loops for increments equal to one.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)