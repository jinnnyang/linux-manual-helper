---
title: mpe_draw_points(4) - Linux man page
source: "https://linux.die.net/man/4/mpe_draw_points"
---

# mpe_draw_points(4) - Linux man page

## Name

MPE_Draw_points - Draws points on an X Windows display

## Synopsis

```
#include "mpe.h"
int MPE_Draw_points( handle, points, npoints )
MPE_XGraph handle;
MPE_Point *points;
int npoints;
```

## Input Parameters

**handle**

- MPE graphics handle

**points**

- list of points to draw
**npoints**
: - number of points to draw

## Notes For Fortran Interface

The Fortran interface to this routine is different from its C counterpart and it has an additional argument, ierr, at the end of the argument list, i.e. the returned function value (the error code) in C interface is returned as the additional argument in Fortran interface. The Fortran interface is invoked with the CALL statement.

All MPI and MPE objects, MPI_Comm, MPE_XGraph and MPE_Color, are of type INTEGER in Fortran.

## Location

mpe_graphics.c