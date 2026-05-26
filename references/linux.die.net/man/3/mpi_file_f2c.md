---
title: mpi_file_f2c(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_file_f2c"
---

# mpi_file_f2c(3) - Linux man page

## Name

MPI_File_f2c - Translates a Fortran file handle to a C file handle

## Synopsis

```
MPI_File MPI_File_f2c(MPI_Fint fh)
```

## Input Parameters

**fh**

- Fortran file handle (integer)

## Return Value

C file handle (handle)

## Location

file_f2c.c