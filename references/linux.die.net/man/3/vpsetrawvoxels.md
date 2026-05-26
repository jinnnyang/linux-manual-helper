---
title: "vpsetrawvoxels(3): specify array of volume data - Linux man page"
source: "https://linux.die.net/man/3/vpsetrawvoxels"
---

# vpsetrawvoxels(3) - Linux man page

## Name

vpSetRawVoxels - specify an array of volume data

## Synopsis

#include <volpack.h>

vpResult

**vpSetRawVoxels(** *vpc, voxels, size, xstride, ystride, zstride* **)**
: 
  vpContext * *vpc;*
  
  void * *voxels;*
  
  int *size;*
  
  int *xstride, ystride, zstride;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

*voxels*

3D array of voxels.

*size*

Size of the voxel array in bytes.
*xstride*
: Number of bytes from the beginning of one voxel to the beginning of the next voxel in the first array dimension.

*ystride*
: Number of bytes from the beginning of one voxel to the beginning of the next voxel in the second array dimension.

*zstride*
: Number of bytes from the beginning of one voxel to the beginning of the next voxel in the third array dimension.

## Description

**vpSetRawVoxels** is used to specify a 3D array that contains the volume data. The array must be large enough for the volume dimensions specified with **vpSetVolumeSize** and the voxel size specified with **vpSetVoxelSize** . The data in the array may be initialized before or after calling **vpSetRawVoxels** .

Some of the VolPack routines operate faster if the volume is stored in z-major order ( *xstride < ystride < zstride* ) but it is not strictly necessary.

The voxel array is not automatically deallocated when the context is destroyed with **vpDestroyContext** . The application is responsible for managing the memory associated with the volume array.

The voxel array can be a very large data structure, possibly larger than available main memory. It is sometimes possible to precompute the optimized data structures required for the fast rendering algorithm without explicitly allocating a voxel array. See **[vpclassifyscalars](https://linux.die.net/man/3/vpclassifyscalars)** (3).

During the call to **vpSetRawVoxels** , any existing precomputed volume data structures in the context are destroyed.

## State Variables

The current voxel array parameters can be retrieved with the following state variable codes (see **[vpgeti](https://linux.die.net/man/3/vpgeti)** (3)): VP_VOXEL_DATA, VP_VOXEL_DATA_SIZE, VP_VOXEL_XSTRIDE, VP_VOXEL_YSTRIDE, VP_VOXEL_ZSTRIDE.

## Errors

The routine always returns VP_OK.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3)

## Referenced By

**[vpextract](https://linux.die.net/man/3/vpextract)** (3)