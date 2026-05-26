---
title: "fclose(3): close stream - Linux man page"
source: "https://linux.die.net/man/3/fclose"
---

# fclose(3) - Linux man page

## Name

fclose - close a stream

## Synopsis

**#include <[stdio.h](https://linux.die.net/include/stdio.h)>**

**int fclose(FILE *** *fp* **);**

## Description

The **fclose** () function flushes the stream pointed to by *fp* (writing any buffered output data using ***[fflush](https://linux.die.net/man/3/fflush)** (3)* ) and closes the underlying file descriptor.

## Return Value

Upon successful completion 0 is returned. Otherwise, **EOF** is returned and *errno* is set to indicate the error. In either case any further access (including another call to **fclose** ()) to the stream results in undefined behavior.

## Errors

**EBADF**
: The file descriptor underlying *fp* is not valid.

The **fclose** () function may also fail and set *errno* for any of the errors specified for the routines ***[close](https://linux.die.net/man/2/close)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* or ***[fflush](https://linux.die.net/man/3/fflush)** (3)* .

## Conforming to

C89, C99.

## Notes

Note that **fclose** () only flushes the user-space buffers provided by the C library. To ensure that the data is physically stored on disk the kernel buffers must be flushed too, for example, with ***[sync](https://linux.die.net/man/2/sync)** (2)* or ***[fsync](https://linux.die.net/man/2/fsync)** (2)* .

## See Also

***[close](https://linux.die.net/man/2/close)** (2)* , ***[fcloseall](https://linux.die.net/man/3/fcloseall)** (3)* , ***[fflush](https://linux.die.net/man/3/fflush)** (3)* , ***[fopen](https://linux.die.net/man/3/fopen)** (3)* , ***[setbuf](https://linux.die.net/man/3/setbuf)** (3)*

## Referenced By

**[awk](https://linux.die.net/man/1/awk)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain_fclose](https://linux.die.net/man/3/explain_fclose)** (3), **[explain_fclose_or_die](https://linux.die.net/man/3/explain_fclose_or_die)** (3), **[fmemopen](https://linux.die.net/man/3/fmemopen)** (3), **[fopencookie](https://linux.die.net/man/3/fopencookie)** (3), **[popen](https://linux.die.net/man/3/popen)** (3), **[xdr](https://linux.die.net/man/3/xdr)** (3)