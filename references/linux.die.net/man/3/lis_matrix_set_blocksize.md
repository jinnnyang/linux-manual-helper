---
title: lis_matrix_set_blocksize(3) - Linux man page
source: "https://linux.die.net/man/3/lis_matrix_set_blocksize"
---

# lis_matrix_set_blocksize(3) - Linux man page

## Name

lis_matrix_set_blocksize - assign the block size of the matrix

## Synopsis

#include "lis.h"

**LIS_INT lis_matrix_set_blocksize** ( **LIS_MATRIX A** , **LIS_INT bnr** , **LIS_INT bnc** , **LIS_INT row** [], **LIS_INT col** []);

## Description

Assign the block size of the BSR, BSC, and VBR formats.

## Input

**A**
: The matrix

**bnr**
: The row block size of the BSR (BSC) format or the number of row blocks of the VBR format

**bnc**
: 
  The column block size of the BSR (BSC) format or the number of column
  
  blocks of the VBR format

**row**
: 
  The array of the row division information
  
  about the VBR format

**column**
: 
  The array of the column division information
  
  about the VBR format

## Exit Status

The following exit values are returned:

0
: The process is normally terminated

unspecified
: An error occurred

## Note

## See Also

***[lis](https://linux.die.net/man/3/lis)** (3)*

[http://www.ssisc.org/lis/](http://www.ssisc.org/lis/)