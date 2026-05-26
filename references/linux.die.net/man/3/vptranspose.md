---
title: "vptranspose(3): transpose volume - Linux man page"
source: "https://linux.die.net/man/3/vptranspose"
---

# vptranspose(3) - Linux man page

## Name

vpTranspose - transpose a volume

## Synopsis

#include <volpack.h>

vpResult

**vpTranspose(** *vpc, axis* **)**
: 
  vpContext * *vpc;*
  
  int *axis;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*axis*

Axis which should have the smallest stride after transposing (VP_X_AXIS, VP_Y_AXIS or VP_Z_AXIS).

## Description

**vpTranspose** is used to transpose the 3D voxel array to optimize the memory stride for a particular principal viewing axis. The intended way to use this function is to set the viewing transformation, call **vpGeti** with the VP_VIEW_AXIS argument to find the corresponding viewing axis, and then call **vpTranspose** with that axis. Transposing the data changes the arrangement of the data stored in the 3D voxel array. The voxel stride state variables are updated to reflect this change, so the viewing transformation does not need to be changed after transposing. If the volume is already transposed for the requested axis then it returns immediately without modifying the voxel array.

This function is useful only for rendering large 3D voxel arrays. This function has no affect on the preclassified volume data.

## State Variables

Relevant variables may be retrieved with the following state variable codes (see **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)): VP_VIEW_AXIS, VP_VOXEL_XSTRIDE, VP_VOXEL_YSTRIDE, VP_VOXEL_ZSTRIDE.

## Errors

The normal return value is VP_OK. The following error return values are possible:

VPERROR_BAD_OPTION
: The *axis* argument is invalid.

VPERROR_BAD_VOLUME
: The 3D voxel array is missing or invalid.

VPERROR_BAD_VOXEL
: The voxel fields are incorrectly specified.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)