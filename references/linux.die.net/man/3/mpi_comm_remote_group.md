---
title: mpi_comm_remote_group(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_comm_remote_group"
---

# mpi_comm_remote_group(3) - Linux man page

## Name

MPI_Comm_remote_group - Accesses the remote group associated with the given inter-communicator

## Synopsis

```
#include "mpi.h"
int MPI_Comm_remote_group ( MPI_Comm comm, MPI_Group *group )
```

## Input Parameter

**comm**

- Communicator (must be intercommunicator)

## Output Parameter

**group**

- remote group of communicator

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Errors

All MPI routines (except *MPI_Wtime* and *MPI_Wtick* ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with *MPI_Errhandler_set* ; the predefined error handler *MPI_ERRORS_RETURN* may be used to cause error values to be returned. Note that MPI does **not** guarentee that an MPI program can continue past an error.

**MPI_SUCCESS**
: - No error; MPI routine completed successfully.

**MPI_ERR_COMM**
: - Invalid communicator. A common error is to use a null communicator in a call (not even allowed in *MPI_Comm_rank* ).

## Location

comm_rgroup.c