---
title: an_set_blocking(3) - Linux man page
source: "https://linux.die.net/man/3/an_set_blocking"
---

# an_set_blocking(3) - Linux man page

## Name

an_set_blocking - set whether sockets should wait for IO

## Synopsis

**#include <antinat.h>**

**int an_set_blocking(ANCONN** *s* **, unsigned short** *blockingstatus* **);**

## Description

The ***an_set_blocking** (3)* function is used to switch sockets between blocking and non-blocking mode. In blocking mode, calls to read data from a socket will wait until some data is available to be read; in nonblocking mode, these calls will return immediately with an error condition. The only parts of the library which currently support non-blocking operation are in ***[an_recv](https://linux.die.net/man/3/an_recv)** (3)* and ***[an_send](https://linux.die.net/man/3/an_send)** (3)* . Currently, all other calls will silently switch to blocking mode, perform the operation, then switch back to the original blocking status. In order to switch to blocking mode, specify a zero parameter for *blockingstatus* . Use a non-zero parameter for non-blocking mode. Blocking mode is the default for all sockets.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

*blockingstatus* is set to zero to switch the socket into blocking mode, or non-zero to set into non-blocking mode.

## Return Value

This call returns **AN_ERROR_SUCCESS** to indicate successful completion.

## Errors

There is no error return.

## See Also

***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>