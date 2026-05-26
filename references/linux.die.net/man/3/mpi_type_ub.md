---
title: "mpi_type_ub(3): Returns upper bound of datatype - Linux man page"
source: "https://linux.die.net/man/3/mpi_type_ub"
---

# mpi_type_ub(3) - Linux man page

## Name

MPI_Type_ub - Returns the upper bound of a datatype

## Synopsis

```
#include "mpi.h"
int MPI_Type_ub ( MPI_Datatype datatype, MPI_Aint *displacement )
```

## Input Parameters

**datatype**

: - datatype (handle)

## Output Parameter

**displacement**

: - displacement of upper bound from origin, in bytes (integer)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Errors

All MPI routines (except *MPI_Wtime* and *MPI_Wtick* ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with *MPI_Errhandler_set* ; the predefined error handler *MPI_ERRORS_RETURN* may be used to cause error values to be returned. Note that MPI does **not** guarentee that an MPI program can continue past an error.

**MPI_SUCCESS**
: - No error; MPI routine completed successfully.

**MPI_ERR_TYPE**
: - Invalid datatype argument. May be an uncommitted MPI_Datatype (see *MPI_Type_commit* ).

**MPI_ERR_ARG**
: - Invalid argument. Some argument is invalid and is not identified by a specific error class (e.g., *MPI_ERR_RANK* ).

## Location

type_ub.c