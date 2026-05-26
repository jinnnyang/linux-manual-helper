---
title: izamax(l) - Linux man page
source: "https://linux.die.net/man/l/izamax"
---

# izamax(l) - Linux man page

## Name

IZAMAX - IZAMAX find the index of element having max

## Synopsis

INTEGER FUNCTION

IZAMAX(N,ZX,INCX)

INTEGER

INCX,N

DOUBLE

COMPLEX ZX(*)

## Purpose

IZAMAX finds the index of element having max. absolute value.

## Further Details

jack dongarra, 1/15/85.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)