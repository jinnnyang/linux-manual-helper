---
title: icamax(l) - Linux man page
source: "https://linux.die.net/man/l/icamax"
---

# icamax(l) - Linux man page

## Name

ICAMAX - ICAMAX find the index of element having max

## Synopsis

INTEGER FUNCTION

ICAMAX(N,CX,INCX)

INTEGER

INCX,N

COMPLEX

CX(*)

## Purpose

ICAMAX finds the index of element having max. absolute value.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)