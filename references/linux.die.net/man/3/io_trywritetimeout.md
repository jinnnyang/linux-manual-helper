---
title: io_trywritetimeout(3) - Linux man page
source: "https://linux.die.net/man/3/io_trywritetimeout"
---

# io_trywritetimeout(3) - Linux man page

## Name

io_trywritetimeout - write to a descriptor without blocking

## Syntax

**#include <io.h>**

int **io_trywritetimeout** (int64 fd,const char* buf,int64 len);

## Description

io_trywritetimeout is identical to io_trywrite, with the following exception: if

> [bu]
> : io_trywrite returns -1 (the descriptor is not ready for writing), and
> 
> [bu]
> : the descriptor has a timeout, and
> 
> [bu]
> : the write attempt was after the descriptor's timeout,

then io_trywritetimeout instead returns -2, with errno set to ETIMEDOUT.

## See Also

***[io_nonblock](https://linux.die.net/man/3/io_nonblock)** (3)* , ***io_waitwrite** (3)* , ***[io_trywrite](https://linux.die.net/man/3/io_trywrite)** (3)*