---
title: io_passfd(3) - Linux man page
source: "https://linux.die.net/man/3/io_passfd"
---

# io_passfd(3) - Linux man page

## Name

io_passfd - pass a file descriptor over a Unix Domain socket

## Syntax

**#include <io.h>**

int **io_passfd** (int64 sock,int64 fd);

## Description

io_passfd transfers the file descriptor *fd* over the Unix Domain socket *sock* . This works much like ***[dup](https://linux.die.net/man/2/dup)** (2)* , only that the copy of the descriptor appears not in this process but at the other end of the Unix Domain socket (which therefore must be a process on the same system).

The peer can then use ***[io_receivefd](https://linux.die.net/man/3/io_receivefd)** (3)* to receive the file descriptor.

Note that the passed descriptor stays open in the sending process.

## Return Value

io_passfd returns 0 on success, -1 on error (setting errno accordingly).

## See Also

***[io_receivefd](https://linux.die.net/man/3/io_receivefd)** (3)*