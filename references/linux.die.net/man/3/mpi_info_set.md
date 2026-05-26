---
title: "mpi_info_set(3): Adds pair to info - Linux man page"
source: "https://linux.die.net/man/3/mpi_info_set"
---

# mpi_info_set(3) - Linux man page

## Name

MPI_Info_set - Adds a (key,value) pair to info

## Synopsis

```
#include "mpi.h"
int MPI_Info_set(MPI_Info info, char *key, char *value)
```

## Input Parameters

**info**

- info object (handle)

**key**

- key (string)

**value**

- value (string)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Location

info_set.c