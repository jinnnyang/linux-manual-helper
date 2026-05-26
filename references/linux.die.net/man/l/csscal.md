---
title: csscal(l) - Linux man page
source: "https://linux.die.net/man/l/csscal"
---

# csscal(l) - Linux man page

## Name

CSSCAL - CSSCAL scale a complex vector by a real constant

## Synopsis

SUBROUTINE CSSCAL(N,SA,CX,INCX)

REAL

SA

INTEGER

INCX,N

COMPLEX

CX(*)

## Purpose

CSSCAL scales a complex vector by a real constant.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)