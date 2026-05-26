---
title: "mpi_file_get_size(3): Returns file size - Linux man page"
source: "https://linux.die.net/man/3/mpi_file_get_size"
---

# mpi_file_get_size(3) - Linux man page

## Name

MPI_File_get_size - Returns the file size

## Synopsis

```
int MPI_File_get_size(MPI_File mpi_fh, MPI_Offset *size)
```

## Input Parameters

**fh**

- file handle (handle)

## Output Parameters

**size**

- size of the file in bytes (nonnegative integer)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Location

get_size.c