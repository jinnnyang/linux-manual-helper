---
title: "lis_vector_scale(3): multiply vector by scalar - Linux man page"
source: "https://linux.die.net/man/3/lis_vector_scale"
---

# lis_vector_scale(3) - Linux man page

## Name

lis_vector_scale - multiply the vector by the scalar

## Synopsis

#include "lis.h"

**LIS_INT lis_vector_scale** ( **LIS_SCALAR alpha** , **LIS_VECTOR x** );

## Description

Multiply vector *x* by scalar *alpha* .

## Input

**alpha**
: The scalar value *alpha*

**x**
: 
  The
  
  vector

## Output

**x**
: *alpha * x* (vector *x* is overwritten)

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)