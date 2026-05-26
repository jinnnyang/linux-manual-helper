---
title: "mpi_type_set_name(3): Sets name of data type - Linux man pagetemu"
source: "https://linux.die.net/man/3/mpi_type_set_name"
---

# mpi_type_set_name(3) - Linux man page

## Name

**MPI_Type_set_name** - Sets the name of a data type.

## Syntax

## C Syntax

```
#include <mpi.h>
int MPI_Type_set_name(MPI_Datatype  type , char * type_name )
```

## Fortran Syntax

```
INCLUDE 'mpif.h'
MPI_TYPE_SET_NAME( TYPE, TYPE_NAME, IERROR )
```

INTEGER

*TYPE, IERROR*

CHARACTER*(*) *TYPE_NAME*

## C++ Syntax

```
#include <mpi.h>
void MPI::Datatype::Set_name(const char*  type_name )
```

## INPUT/OUTPUT PARAMETER

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEE7RVU5alGKlNMGQEv4wFG0&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/3fb93b6d-4bfe-4314-b9ae-1fe545f69151.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/Fancyalgo/VirtualModelMatting/1ef5daf9fe37709c9497564be12a140d.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/babc11714b7540ab98936611467c5392-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaTRhDhViUamAlv96tASx1xVxux-pfcIThujVTIwwiyV39cWlOazkwOiY1_YhQhGI_sqfrN4dI4Nn5r6EKX5Waia-BJ9kg)

type

Data type for which the identifier is to be set (handle).

## Input Parameter

type_name

The character string remembered as the name (string).

## Output Parameter

IERROR

Fortran only: Error status (integer).

## Description

MPI_Type_set_name associates a printable identifier with an MPI data type.

## Errors

Almost all MPI routines return an error value; C routines as the value of the function and Fortran routines in the last argument. C++ functions do not return errors. If the default error handler is set to MPI::ERRORS_THROW_EXCEPTIONS, then on error the C++ exception mechanism will be used to throw an MPI:Exception object.

Before the error value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job, except for I/O function errors. The error handler may be changed with MPI_Comm_set_errhandler; the predefined error handler MPI_ERRORS_RETURN may be used to cause error values to be returned. Note that MPI does not guarantee that an MPI program can continue past an error.

## See Also

MPI_Type_get_name