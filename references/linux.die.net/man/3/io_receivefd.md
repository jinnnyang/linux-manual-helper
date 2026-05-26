---
title: io_receivefd(3) - Linux man page
source: "https://linux.die.net/man/3/io_receivefd"
---

# io_receivefd(3) - Linux man page

## Name

io_receivefd - receive a file descriptor over a Unix Domain socket

## Syntax

**#include <io.h>**

int64 **io_receivefd** (int64 sock);

## Description

io_receivefd receives a file descriptor from the Unix Domain socket *sock* . You can send a descriptor using ***[io_passfd](https://linux.die.net/man/3/io_passfd)** (3)* .

io_receivefd returns -1 on error or the file descriptor.

The underlying Unix API can send more than one descriptor at the time. This function expects only one descriptor and will return the first one if more than one were sent.

## See Also

***[io_passfd](https://linux.die.net/man/3/io_passfd)** (3)*