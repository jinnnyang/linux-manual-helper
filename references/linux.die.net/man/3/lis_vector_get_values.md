---
title: lis_vector_get_values(3) - Linux man page
source: "https://linux.die.net/man/3/lis_vector_get_values"
---

# lis_vector_get_values(3) - Linux man page

## Name

lis_vector_get_values - get the values of the rows of the vector

## Synopsis

#include "lis.h"

**LIS_INT lis_vector_get_values** ( **LIS_INT flag** , **LIS_INT i** , **LIS_SCALAR value** , **LIS_VECTOR v** );

## Description

Get scalar *value* [ *i* ] of the *start+i* -th row of the vector *v* , where *i* =0,1,..., *count* -1.

## Input

**start**
: 
  The
  
  starting location

**count**
: The number of the values to get

**v**
: The source vector

## Output

**value**
: The value to store the scalar values

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: 
  An
  
  error occurred

## Note

For the multiprocessing environment, the *start+i* -th row of the global vector must be specified.

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)