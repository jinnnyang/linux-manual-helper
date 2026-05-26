---
title: vpidentitymatrix(3) - Linux man page
source: "https://linux.die.net/man/3/vpidentitymatrix"
---

# vpidentitymatrix(3) - Linux man page

## Name

vpIdentityMatrix - load the identity matrix into the current transformation matrix

## Synopsis

#include <volpack.h>

vpResult

**vpIdentityMatrix(** *vpc* **)**
: vpContext **vpc;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

## Description

**vpIdentityMatrix** is used to load a 4-by-4 identity matrix into the current transformation matrix. Use **vpCurrentMatrix** to set the current transformation matrix.

## Errors

The return value is always VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3), **[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3), **[vpgetmatrix](https://linux.die.net/man/3/vpgetmatrix)** (3)