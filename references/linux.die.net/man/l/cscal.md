---
title: "cscal(l): CSCAL scale vector by constant - Linux man page"
source: "https://linux.die.net/man/l/cscal"
---

# cscal(l) - Linux man page

## Name

CSCAL - CSCAL scale a vector by a constant

## Synopsis

SUBROUTINE CSCAL(N,CA,CX,INCX)

COMPLEX

CA

INTEGER

INCX,N

COMPLEX

CX(*)

## Purpose

CSCAL scales a vector by a constant.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)