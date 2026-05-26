---
title: "mpi_info_free(3): Frees info object - Linux man page"
source: "https://linux.die.net/man/3/mpi_info_free"
---

# mpi_info_free(3) - Linux man page

## Name

MPI_Info_free - Frees an info object

## Synopsis

```
#include "mpi.h"
int MPI_Info_free(MPI_Info *info)
```

## Input Parameters

**info**

- info object (handle)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Location

info_free.c