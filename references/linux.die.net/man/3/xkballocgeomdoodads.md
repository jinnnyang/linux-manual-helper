---
title: xkballocgeomdoodads(3) - Linux man page
source: "https://linux.die.net/man/3/xkballocgeomdoodads"
---

# xkballocgeomdoodads(3) - Linux man page

## Name

XkbAllocGeomDoodads - Allocate doodads that are global to a keyboard geometry

## Synopsis

**Status XkbAllocGeomDoodads (XkbGeometryPtr** *geom* **, int** *num_needed* **);**

## Arguments

*- geom*

geometry for which doodads should be allocated
*- num_needed*
: number of new doodads required

## Description

Xkb provides a number of functions to allocate and free subcomponents of a keyboard geometry. Use these functions to create or modify keyboard geometries. Note that these functions merely allocate space for the new **element** (s), and it is up to you to fill in the values explicitly in your code. These allocation functions increase *sz_** but never touch *num_** (unless there is an allocation failure, in which case they reset both *sz_** and *num_** to zero). These functions return Success if they succeed, BadAlloc if they are not able to allocate space, or BadValue if a parameter is not as expected.

*XkbAllocGeomDoodads* allocates *num_needed* doodads and adds them to the specified geometry *geom.* No initialization of the doodads is done.

## Diagnostics

**BadAlloc**

Unable to allocate storage

**BadValue**

An argument is out of range

## Referenced By

**[xkbaddgeomdoodad](https://linux.die.net/man/3/xkbaddgeomdoodad)** (3)