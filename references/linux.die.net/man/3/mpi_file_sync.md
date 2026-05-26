---
title: mpi_file_sync(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_file_sync"
---

# mpi_file_sync(3) - Linux man page

## Name

MPI_File_sync - Causes all previous writes to be transferred to the storage device

## Synopsis

```
int MPI_File_sync(MPI_File mpi_fh)
```

## Input Parameters

**fh**

- file handle (handle)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Location

fsync.c