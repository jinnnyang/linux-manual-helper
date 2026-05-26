---
title: vpmultmatrix(3) - Linux man page
source: "https://linux.die.net/man/3/vpmultmatrix"
---

# vpmultmatrix(3) - Linux man page

## Name

vpMultMatrix - multiply the current transformation matrix by another matrix

## Synopsis

#include <volpack.h>

vpResult

**vpMultMatrix(** *vpc, m* **)**
: 
  vpContext * *vpc;*
  
  vpMatrix4 *m;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*m*

Input matrix.

## Description

**vpMultMatrix** is used to multiply the current transformation matrix by an arbitrary 4-by-4 transformation matrix. Use **vpCurrentMatrix** to set the current transformation matrix. By default, the matrix is post-multiplied (N = N* *m* where N is the current matrix and *m* is the argument to **vpMultMatrix** ). The VP_CONCAT_MODE option to **vpSeti** can be used to select pre-multiplication.

## State Variables

The current matrix concatenation parameters can be retrieved with the following state variable codes (see **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)): VP_CURRENT_MATRIX, VP_CONCAT_MODE.

## Errors

The return value is always VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3), **[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3)