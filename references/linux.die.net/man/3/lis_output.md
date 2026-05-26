---
title: "lis_output(3): matrix/vector data - Linux man page"
source: "https://linux.die.net/man/3/lis_output"
---

# lis_output(3) - Linux man page

## Name

lis_output - write the matrix and vector data

## Synopsis

#include "lis.h"

**LIS_INT lis_output** ( **LIS_MATRIX A** , **LIS_VECTOR b** , **LIS_VECTOR x** , **LIS_INT format *, **char *filename***** );

## Description

Write the matrix and vector data to the external file.

## Input

**A**
: The matrix

**b**
: The right hand side vector (If no vector is written to the external file, then **NULL** must be input.)

**x**
: The solution (If no vector is written to the external file, then **NULL** must be input.)

**format**
LIS_FMT_MM

The Matrix Market format

**filename**
: 
  The destination
  
  file

## Output

**None**

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)