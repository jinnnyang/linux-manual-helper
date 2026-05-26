---
title: vpsetmatrix(3) - Linux man page
source: "https://linux.die.net/man/3/vpsetmatrix"
---

# vpsetmatrix(3) - Linux man page

## Name

vpSetMatrix - load a matrix into the current transformation matrix

## Synopsis

#include <volpack.h>

vpResult

**vpSetMatrix(** *vpc, m* **)**
: 
  vpContext * *vpc;*
  
  vpMatrix4 *m;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*m*

Input matrix.

## Description

**vpSetMatrix** is used to load a 4-by-4 transformation matrix into the current transformation matrix. Use **vpCurrentMatrix** to set the current transformation matrix.

## State Variables

The current transformation matrix parameters can be retrieved with the following state variable codes (see **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)): VP_CURRENT_MATRIX.

## Errors

The return value is always VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3), **[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3), **[vpgetmatrix](https://linux.die.net/man/3/vpgetmatrix)** (3)