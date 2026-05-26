---
title: "mpi_win_set_name(3): Sets name of window - Linux man page"
source: "https://linux.die.net/man/3/mpi_win_set_name"
---

# mpi_win_set_name(3) - Linux man page

## Name

**MPI_Win_set_name** - Sets the name of a window.

## Syntax

## C Syntax

```
#include <mpi.h>
int MPI_Win_set_name(MPI_Win  win , char * win_name )
```

## Fortran Syntax

```
INCLUDE 'mpif.h'
MPI_WIN_SET_NAME( WIN, WIN_NAME, IERROR )
```

INTEGER *WIN, IERROR*

CHARACTER*(*) *WIN_NAME*

## C++ Syntax

```
#include <mpi.h>
void MPI::Win::Set_name(const char*  win_name )
```

## INPUT/OUTPUT PARAMETER

win

Window whose identifier is to be set (handle).

## Input Parameter

win_name

The character string used as the name (string).

## Output Parameter

IERROR

Fortran only: Error status (integer).

## Description

## Errors

Almost all MPI routines return an error value; C routines as the value of the function and Fortran routines in the last argument. C++ functions do not return errors. If the default error handler is set to MPI::ERRORS_THROW_EXCEPTIONS, then on error the C++ exception mechanism will be used to throw an MPI:Exception object.

Before the error value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job, except for I/O function errors. The error handler may be changed with MPI_Comm_set_errhandler; the predefined error handler MPI_ERRORS_RETURN may be used to cause error values to be returned. Note that MPI does not guarantee that an MPI program can continue past an error.