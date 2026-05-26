---
title: saxpy(l) - Linux man page
source: "https://linux.die.net/man/l/saxpy"
---

# saxpy(l) - Linux man page

## Name

SAXPY - SAXPY constant times a vector plus a vector

## Synopsis

: 
  SUBROUTINE SAXPY(N,SA,SX,INCX,SY,INCY)
  
  REAL

SA

: 
  INTEGER

INCX,INCY,N

REAL

SX(*),SY(*)

## Purpose

SAXPY constant times a vector plus a vector. uses unrolled loop for increments equal to one.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)