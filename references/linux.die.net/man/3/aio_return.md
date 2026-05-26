---
title: aio_return(3) - Linux man page
source: "https://linux.die.net/man/3/aio_return"
---

# aio_return(3) - Linux man page

## Name

aio_return - get return status of asynchronous I/O operation

## Synopsis

**#include <[aio.h](https://linux.die.net/include/aio.h)>**

**ssize_t aio_return(struct aiocb *** *aiocbp* **);**

Link with *-lrt* .

## Description

The **aio_return** () function returns the final return status for the asynchronous I/O request with control block pointed to by *aiocbp* . (See ***[aio](https://linux.die.net/man/7/aio)** (7)* for a description of the *aiocb* structure.)

This function should be called only once for any given request, after ***[aio_error](https://linux.die.net/man/3/aio_error)** (3)* returns something other than **EINPROGRESS** .

## Return Value

If the asynchronous I/O operation has completed, this function returns the value that would have been returned in case of a synchronous ***[read](https://linux.die.net/man/2/read)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[fsync](https://linux.die.net/man/2/fsync)** (2)* or ***[fdatasync](https://linux.die.net/man/2/fdatasync)** (2)* , call.

If the asynchronous I/O operation has not yet completed, the return value and effect of **aio_return** () are undefined.

## Errors

**EINVAL**
: *aiocbp* does not point at a control block for an asynchronous I/O request of which the return status has not been retrieved yet.

**ENOSYS**
: **aio_return** () is not implemented.

## Versions

The **aio_return** () function is available since glibc 2.1.

## Conforming to

POSIX.1-2001, POSIX.1-2008.

## Example

See ***[aio](https://linux.die.net/man/7/aio)** (7)* .

## See Also

***[aio_cancel](https://linux.die.net/man/3/aio_cancel)** (3)* , ***[aio_error](https://linux.die.net/man/3/aio_error)** (3)* , ***[aio_fsync](https://linux.die.net/man/3/aio_fsync)** (3)* , ***[aio_read](https://linux.die.net/man/3/aio_read)** (3)* , ***[aio_suspend](https://linux.die.net/man/3/aio_suspend)** (3)* , ***[aio_write](https://linux.die.net/man/3/aio_write)** (3)* , ***[lio_listio](https://linux.die.net/man/3/lio_listio)** (3)* , ***[aio](https://linux.die.net/man/7/aio)** (7)*