---
title: vpshadetable(3) - Linux man page
source: "https://linux.die.net/man/3/vpshadetable"
---

# vpshadetable(3) - Linux man page

## Name

vpShadeTable - compute the contents of the shading lookup table

## Synopsis

#include <volpack.h>

vpResult

**vpShadeTable(** *vpc* **)**
: vpContext * *vpc;*

## Arguments

*vpc*

VolPack context from **vpCreateContext.**

## Description

**vpShadeTable** computes the contents of the shading lookup table previously specified with **vpLookupShader** . For each entry in the table, the Phong shading equation is evaluated using the current lighting properties (as specified with **vpSetLight** ), material properties (as specified with **vpSetMaterial** ), and viewing parameters (as specified with the view transformation commands). See **[vpsetmaterial](https://linux.die.net/man/3/vpsetmaterial)** (3) for a description of the shading calculation.

This function should be called before rendering a volume if any of the lighting or material properties have changed or if the viewpoint has changed since the last call to **vpShadeTable** . It should not be called if shading is performed using a callback function or if the shading lookup tables are initialized by a user-defined routine.

There is one state variable that affects the operation of **vpShadeTable** . If VP_CLAMP_SHADE_TABLE is enabled (see **[vpenable](https://linux.die.net/man/3/vpenable)** (3)), then values are clamped to the range 0.0-255.0 before they are stored in the table. If this option is not enabled then no clamping is performed. Clamping is enabled by default, but can be turned off to achieve special effects. For example, if all of the voxels in a data set have very low opacity then the rendered image may be very dark. To brighten it, multiply all of the material parameter coefficients by a constant, possibly making the values exceed 1.0, and turn off clamping.

## Errors

The normal return value is VP_OK. The following error return values are possible:

VPERROR_SINGULAR
: One of the current view transformation matrices is singular.

VPERROR_BAD_SHADER
: The shading lookup tables are sized incorrectly, or one of the voxel fields used to index the tables is invalid, or the number of material types is invalid.

VPERROR_BAD_SHADOW
: The angle between the shadow light vector and the viewing direction is too large (must be less than 45 degrees). Either change the light direction or disable shadows (see vpSetShadowLookupShader).

## See Also

**[volpack](https://linux.die.net/man/3/volpack)** (3), **[vpcreatecontext](https://linux.die.net/man/3/vpcreatecontext)** (3), **[vpcurrentmatrix](https://linux.die.net/man/3/vpcurrentmatrix)** (3), **[vpsetlookupshader](https://linux.die.net/man/3/vpsetlookupshader)** (3), **[vpsetlight](https://linux.die.net/man/3/vpsetlight)** (3), **[vpsetmaterial](https://linux.die.net/man/3/vpsetmaterial)** (3)

## Referenced By

**[vpgeti](https://linux.die.net/man/3/vpgeti)** (3), **[vpsetshadowlookupshader](https://linux.die.net/man/3/vpsetshadowlookupshader)** (3), **[vpvolumenormals](https://linux.die.net/man/3/vpvolumenormals)** (3)