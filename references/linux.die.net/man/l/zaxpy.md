---
title: zaxpy(l) - Linux man page
source: "https://linux.die.net/man/l/zaxpy"
---

# zaxpy(l) - Linux man page

## Name

ZAXPY - ZAXPY constant times a vector plus a vector

## Synopsis

: 
  SUBROUTINE ZAXPY(N,ZA,ZX,INCX,ZY,INCY)
  
  DOUBLE

COMPLEX ZA

: 
  INTEGER

INCX,INCY,N

DOUBLE

COMPLEX ZX(*),ZY(*)

## Purpose

ZAXPY constant times a vector plus a vector.

## Further Details

jack dongarra, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)