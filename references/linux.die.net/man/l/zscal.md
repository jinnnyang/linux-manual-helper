---
title: "zscal(l): ZSCAL scale vector by constant - Linux man page"
source: "https://linux.die.net/man/l/zscal"
---

# zscal(l) - Linux man page

## Name

ZSCAL - ZSCAL scale a vector by a constant

## Synopsis

SUBROUTINE ZSCAL(N,ZA,ZX,INCX)

DOUBLE

COMPLEX ZA

INTEGER

INCX,N

DOUBLE

COMPLEX ZX(*)

## Purpose

ZSCAL scales a vector by a constant.

## Further Details

jack dongarra, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)