---
title: math2oogl(1) - Linux man page
source: "https://linux.die.net/man/1/math2oogl"
---

# math2oogl(1) - Linux man page

## Name

math2oogl - convert Mathematica grphics object to OOGL format

## Synopsis

**math2oogl**  
**math2oogl -togeomview** *objectname geomview-path*

## Description

This manual page documents briefly the **math2oogl** command.

**math2oogl** converts Mathematica graphics objects, read from standard input, to OOGL format, written to standard output. SurfaceGraphics and MeshGraphics objects are converted to an OOGL MESH; a Graphics3D object is converted to OFF; and a BezierPatch is converted to a BEZuvn.

Note that we expect the graphics objects to have been processed as in OOGL.m, i.e. provide dimension and meshrange information and print out the colors before the points for SurfaceGraphics objects, and convert the characters "(){}, " to a newline.

## Files

*/usr/share/geomview/mathematica/OOGL.m*

## See Also

***[geomview](https://linux.die.net/man/1/geomview)** (1)* .

## Author

This manual page was written by Steve Robbins <[steven.robbins@videotron.ca](mailto:steven.robbins@videotron.ca)>, for the Debian GNU/Linux system (but may be used by others).