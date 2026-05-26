---
title: mpi_info_c2f(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_info_c2f"
---

# mpi_info_c2f(3) - Linux man page

## Name

MPI_Info_c2f - Translates a C info handle to a Fortran info handle

## Synopsis

```
#include "mpi.h"
MPI_Fint MPI_Info_c2f(MPI_Info info)
```

## Input Parameters

**info**

- C info handle (integer)

## Return Value

Fortran info handle (handle)

## Location

info_c2f.c