---
title: "drot(l): DROT applie plane rotation - Linux man page"
source: "https://linux.die.net/man/l/drot"
---

# drot(l) - Linux man page

## Name

DROT - DROT applie a plane rotation

## Synopsis

: 
  SUBROUTINE DROT(N,DX,INCX,DY,INCY,C,S)
  
  DOUBLE

PRECISION C,S

: 
  INTEGER

INCX,INCY,N

DOUBLE

PRECISION DX(*),DY(*)

## Purpose

DROT applies a plane rotation.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)