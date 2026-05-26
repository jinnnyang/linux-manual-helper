---
title: mpi_send_init(3) - Linux man pagetemu
source: "https://linux.die.net/man/3/mpi_send_init"
---

# mpi_send_init(3) - Linux man page

## Name

MPI_Send_init - Builds a handle for a standard send

## Synopsis

```
#include "mpi.h"
int MPI_Send_init( void *buf, int count, MPI_Datatype datatype, int dest,
                  int tag, MPI_Comm comm, MPI_Request *request )
```

## Input Parameters

'9wuvb$&56533>!=|vqc)!273794&4*'76455ptpf/%72;27?45!=wu}a($160016>7&bgipf+!3=04170:%9aihwc)!7277?606'9wuvb$&03134576*>bgipf+!3=062650%9szqa*'7631??13$?ebkpb$&031031;5*>bgipf+!3=25>14;%9aihwc)!7253:043'9efotm(&2056474=&>`dopb/%!=nehu`/!361>5109&>rwvf+!3=37>00:%95u"]" data-creative-load-listener=""> temu ![](https://www.temu.com/api/adx/cm/pixel-google?google_gid=CAESEDoQwXoGgvMp8G6nyotONUo&pixel=true) ![https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/35e1f56df51e4f84ae13d795f99fc90b-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/4c1268c84b23425e959dbdff97d95f85-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/fancy/067979f5-acb1-4f75-af8a-48715d574e01.jpg?imageMogr2/strip/size-limit/200k!/ignore-error/1) ![https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1](https://img.kwcdn.com/product/open/6525a4526a1340038b8962f6a657e369-goods.jpeg?imageMogr2/strip/size-limit/200k!/ignore-error/1)![](//www.google.com/ads/measurement/l?ebcid=ALh7CaQwKRssjtl0nus2WPrIsB29Z7rzSlWYo6uLetWeW-g-_Q_uUmXf-FHrsDZdgmg9JbIhW3LcaOI9y1eTDEqoLEQWO4FVbg)

**buf**

- initial address of send buffer (choice)

**count**

- number of elements sent (integer)
**datatype**
: - type of each element (handle)

**dest**

- rank of destination (integer)

**tag**

- message tag (integer)

**comm**

- communicator (handle) Output Parameter:
**request**
: - communication request (handle)

## Notes For Fortran

All MPI routines in Fortran (except for *MPI_WTIME* and *MPI_WTICK* ) have an additional argument *ierr* at the end of the argument list. *ierr* is an integer and has the same meaning as the return value of the routine in C. In Fortran, MPI routines are subroutines, and are invoked with the *call* statement.

All MPI objects (e.g., *MPI_Datatype* , *MPI_Comm* ) are of type *INTEGER* in Fortran.

## Errors

All MPI routines (except *MPI_Wtime* and *MPI_Wtick* ) return an error value; C routines as the value of the function and Fortran routines in the last argument. Before the value is returned, the current MPI error handler is called. By default, this error handler aborts the MPI job. The error handler may be changed with *MPI_Errhandler_set* ; the predefined error handler *MPI_ERRORS_RETURN* may be used to cause error values to be returned. Note that MPI does **not** guarentee that an MPI program can continue past an error.

**MPI_SUCCESS**
: - No error; MPI routine completed successfully.

**MPI_ERR_COUNT**
: - Invalid count argument. Count arguments must be non-negative; a count of zero is often valid.

**MPI_ERR_TYPE**
: - Invalid datatype argument. May be an uncommitted MPI_Datatype (see *MPI_Type_commit* ).

**MPI_ERR_RANK**
: - Invalid source or destination rank. Ranks must be between zero and the size of the communicator minus one; ranks in a receive ( *MPI_Recv* , *MPI_Irecv* , *MPI_Sendrecv* , etc.) may also be *MPI_ANY_SOURCE* .

**MPI_ERR_TAG**
: - Invalid tag argument. Tags must be non-negative; tags in a receive ( *MPI_Recv* , *MPI_Irecv* , *MPI_Sendrecv* , etc.) may also be *MPI_ANY_TAG* . The largest tag value is available through the the attribute *MPI_TAG_UB* .

**MPI_ERR_COMM**
: - Invalid communicator. A common error is to use a null communicator in a call (not even allowed in *MPI_Comm_rank* ).

**MPI_ERR_INTERN**
: - This error is returned when some part of the MPICH implementation is unable to acquire memory.

## See Also

MPI_Start, MPI_Startall, MPI_Request_free

## Location

create_send.c