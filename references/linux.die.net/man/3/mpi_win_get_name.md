---
title: "mpi_win_get_name(3): Obtains name of window - Linux man pagetemu"
source: "https://linux.die.net/man/3/mpi_win_get_name"
---

# mpi_win_get_name(3) - Linux man page

## Name

**MPI_Win_get_name** - Obtains the name of a window.

## Syntax

## C Syntax

```
#include <mpi.h>
int MPI_Win_get_name(MPI_Win  win , char * win_name , int * resultlen )
```

## Fortran Syntax

```
INCLUDE 'mpif.h'
MPI_WIN_GET_NAME( WIN, WIN_NAME, RESULTLEN, IERROR )
```

INTEGER *WIN, RESULTLEN, IERROR*

CHARACTER*(*) *WIN_NAME*

## C++ Syntax

```
#include <mpi.h>
void MPI::Win::Get_name(char*  win_name , int&  resultlen ) const
```

## Input Parameter

'9wuvb$&56533>!=|vqc)!273794&15$?ebkpb$&03665?07*>bgipf+!3=724404%97$&03651310*>bgipf+!3=72522;%9szqa*'76454152$?wqrf+*01521210%2bejvf/%72;33266!=efdwa*'7644?>27$?ebkpb$&036;234>*>bgipf+!3=7rwvf+!3=041772%9aihwc)!7275bgipf+!3=0763;1%9aihwc)!7256003>'9efotm(&2057577=&>`dopb/%=&temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEIr8_qhjDXVBJ4n6EudZefc&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/111188459d2e40a2bfd7a4551b595d11-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTnj7SKDX_tJ-_uwVeVwE5DuAGXJ6TdhCYqqrspBlX5KV8-YeQSIwkKEI5R4bjs8tLTTW5ZtTh7qicjzrx7Hs1usuq3pw)

win

Window whose name is to be returned (handle).

## Output Parameters

win_name

the Tame previously stored on the window, or an empty string if no such name exists (string).

resultlen

Length of returned name (integer).

IERROR

Fortran only: Error status (integer).

## Description

## Errors

Almost all MPI routines return an error value; C routines as the value of the function and Fortran routines in the last argument. C++ functions do not return errors. If the default error handler is set to MPI::ERRORS_THROW_EXCEPTIONS, then on error the C++ exception mechanism will be used to throw an MPI:Exception object.

Before the error value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job, except for I/O function errors. The error handler may be changed with MPI_Comm_set_errhandler; the predefined error handler MPI_ERRORS_RETURN may be used to cause error values to be returned. Note that MPI does not guarantee that an MPI program can continue past an error.