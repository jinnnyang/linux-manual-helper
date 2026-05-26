---
title: glutwireoctahedron(3) - Linux man page
source: "https://linux.die.net/man/3/glutwireoctahedron"
---

# glutwireoctahedron(3) - Linux man page

## Name

**glutWireOctahedron** - Draw a wireframe octahedron.

## Library

OpenGLUT - geometry

## Synopsis

**#include <openglut.h>**

*void*

**glutWireOctahedron** ( *void* );

: 
  ## Description

This function draws a regular wireframe 8-sided polyhedron centered at the origin. The vertices are at (+/-1, 0, 0), (0, +/-1, 0), (0, 0, +/-1).

## Caveats

We visit the same vertices the same number of times as for the solid octahedron, but the order is different.

Draws every edge twice.

The lines have normals, but the normals are from the facets, rather than upon the edge. If you squint too hard, the lighting on a wireframe octahedron does not look quite right.

## Todo

It may be faster (and look better) to draw each edge once, setting the Normal at each edge. (I don't think that this matters all that much, but a lineloop was proposed for the wire Cube for speed.)

## See Also

**[glutsolidoctahedron](https://linux.die.net/man/3/glutsolidoctahedron)** (3)

BSD Epoch BSD