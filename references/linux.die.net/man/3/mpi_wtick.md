---
title: "mpi_wtick(3): Returns resolution of MPI_Wtime - Linux man page"
source: "https://linux.die.net/man/3/mpi_wtick"
---

# mpi_wtick(3) - Linux man page

## Name

MPI_Wtick - Returns the resolution of MPI_Wtime

## Synopsis

```
#include "mpi.h"
double MPI_Wtick()
```

## Return Value

Time in seconds of the resolution of MPI_Wtime .

## Notes for Fortran

This is a function, declared as *DOUBLE* PRECISION MPI_WTICK() in Fortran.

## Location

wtick.c