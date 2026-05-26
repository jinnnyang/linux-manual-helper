---
title: "srot(l): applies plane rotation - Linux man page"
source: "https://linux.die.net/man/l/srot"
---

# srot(l) - Linux man page

## Name

SROT - applies a plane rotation

## Synopsis

: 
  SUBROUTINE SROT(N,SX,INCX,SY,INCY,C,S)
  
  REAL

C,S

: 
  INTEGER

INCX,INCY,N

REAL

SX(*),SY(*)

## Purpose

applies a plane rotation.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 12/3/93, **array** (1) declarations changed to array(*)