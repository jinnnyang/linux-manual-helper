---
title: "ccopy(l): CCOPY copie vector x to vector y - Linux man page"
source: "https://linux.die.net/man/l/ccopy"
---

# ccopy(l) - Linux man page

## Name

CCOPY - CCOPY copie a vector x to a vector y

## Synopsis

: 
  SUBROUTINE CCOPY(N,CX,INCX,CY,INCY)
  
  INTEGER

INCX,INCY,N

: 
  COMPLEX

CX(*),CY(*)

## Purpose

CCOPY copies a vector x to a vector y.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)