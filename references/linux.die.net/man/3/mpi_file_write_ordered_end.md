---
title: mpi_file_write_ordered_end(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_file_write_ordered_end"
---

# mpi_file_write_ordered_end(3) - Linux man page

## Name

MPI_File_write_ordered_end - Complete a split collective write using shared file pointer

## Synopsis

```
int MPI_File_write_ordered_end(MPI_File mpi_fh, void *buf, MPI_Status *status)
```

## Input Parameters

**fh**

- file handle (handle)

## Output Parameters

**buf**

- initial address of buffer (choice)

**status**

- status object (Status)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Location

write_orde.c