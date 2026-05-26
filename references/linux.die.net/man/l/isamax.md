---
title: isamax(l) - Linux man page
source: "https://linux.die.net/man/l/isamax"
---

# isamax(l) - Linux man page

## Name

ISAMAX - ISAMAX find the index of element having max

## Synopsis

INTEGER FUNCTION

ISAMAX(N,SX,INCX)

INTEGER

INCX,N

REAL

SX(*)

## Purpose

ISAMAX finds the index of element having max. absolute value.

## Further Details

jack dongarra, linpack, 3/11/78.  
modified 3/93 to return if incx .le. 0.  
modified 12/3/93, **array** (1) declarations changed to array(*)