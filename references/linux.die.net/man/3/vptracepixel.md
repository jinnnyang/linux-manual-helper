---
title: vptracepixel(3) - Linux man page
source: "https://linux.die.net/man/3/vptracepixel"
---

# vptracepixel(3) - Linux man page

## Name

vpTracePixel - print a trace of the voxels composited into a pixel

## Synopsis

#include <volpack.h>

vpResult

**vpTracePixel(** *vpc, trace_u, trace_v* **)**
: 
  vpContext * *vpc;*
  
  int *trace_u, trace_v;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**
*trace_u, trace_v*
: Intermediate image coordinates of the pixel to trace.

## Description

This routine is for debugging the rendering algorithms. If *(trace_u, trace_v)* is a valid set of coordinates in the intermediate image then a printout appears during rendering showing a trace of all of the voxels that contribute to the pixel. The intermediate image is not the same as the final image; see **vpGetvpSetImage** (3).

The VolPack library must be compiled with the -DDEBUG compiler option for this function to have any effect.

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3)

## Referenced By

**[vpseti](https://linux.die.net/man/3/vpseti)** (3)