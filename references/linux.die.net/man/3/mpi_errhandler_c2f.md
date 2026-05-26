---
title: mpi_errhandler_c2f(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_errhandler_c2f"
---

# mpi_errhandler_c2f(3) - Linux man page

## Name

MPI_Errhandler_c2f - Convert an error handler from its C representation to its Fortran representation

## Synopsis

```
#include <mpi.h>
MPI_Fint
MPI_Errhandler_c2f(MPI_Errhandler err)
```

## Input Parameter

**err**

- C error handler

## Return Value

**f_handle**

: - Fortran error handler

## Description

This is a non-standard MPI routine. It is mainly here because ROMIO needs it.

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Errors

This function does not return the normal *MPI_SUCCESS* integer value upon success. Instead, it returns a handle to the converted object. If an error occurs, the appropriate NULL handle will be returned.

## See Also

**MPI_Errhandler_c2f** (3)

## More Information

For more information, please see the official MPI Forum web site, which contains the text of both the MPI-1 and MPI-2 standards. These documents contain detailed information about each MPI function (most of which is not duplicated in these man pages).

[http://www.mpi-forum.org/](http://www.mpi-forum.org/)

## Location

handles.c

## Referenced By

**[mpi_errhandler_f2c](https://linux.die.net/man/3/mpi_errhandler_f2c)** (3)