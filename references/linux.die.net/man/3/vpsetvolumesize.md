---
title: "vpsetvolumesize(3): define dimensions of volume - Linux man page"
source: "https://linux.die.net/man/3/vpsetvolumesize"
---

# vpsetvolumesize(3) - Linux man page

## Name

vpSetVolumeSize - define the dimensions of a volume

## Synopsis

#include <volpack.h>

vpResult

**vpSetVolumeSize(** *vpc, xlen, ylen, zlen* **)**
: 
  vpContext * *vpc;*
  
  int *xlen, ylen, zlen;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*xlen*

Size of first dimension of the volume in voxels.

*ylen*

Size of the second dimension of the volume in voxels.

*zlen*

Size of the third dimension of the volume in voxels.

## Description

**vpSetVolumeSize** is used to define the dimensions of a volume. It must be called before volume data is loaded into a rendering context. Any existing precomputed volume data structures in the context are destroyed.

## State Variables

The current volume dimensions may be retrieved with the following state variable codes (see **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)): VP_XLEN, VP_YLEN, VP_ZLEN.

## Errors

The return value is always VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)