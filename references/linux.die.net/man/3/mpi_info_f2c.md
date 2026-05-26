---
title: mpi_info_f2c(3) - Linux man page
source: "https://linux.die.net/man/3/mpi_info_f2c"
---

# mpi_info_f2c(3) - Linux man page

## Name

MPI_Info_f2c - Translates a Fortran info handle to a C info handle

## Synopsis

```
#include "mpi.h"
MPI_Info MPI_Info_f2c(MPI_Fint info)
```

## Input Parameters

**info**

- Fortran info handle (integer)

## Return Value

C info handle (handle)

## Location

info_f2c.c