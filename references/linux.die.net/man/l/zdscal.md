---
title: "zdscal(l): ZDSCAL scale vector by constant - Linux man page"
source: "https://linux.die.net/man/l/zdscal"
---

# zdscal(l) - Linux man page

## Name

ZDSCAL - ZDSCAL scale a vector by a constant

## Synopsis

SUBROUTINE ZDSCAL(N,DA,ZX,INCX)

DOUBLE

PRECISION DA

INTEGER

INCX,N

DOUBLE

COMPLEX ZX(*)

## Purpose

ZDSCAL scales a vector by a constant.

## Further Details

jack dongarra, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)