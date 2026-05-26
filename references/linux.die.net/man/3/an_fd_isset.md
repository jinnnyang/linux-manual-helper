---
title: an_fd_isset(3) - Linux man page
source: "https://linux.die.net/man/3/an_fd_isset"
---

# an_fd_isset(3) - Linux man page

## Name

AN_FD_ISSET - test if an Antinat connection handle is in a socket set.

## Synopsis

**#include <antinat.h>**

**int AN_FD_ISSET(ANCONN** *s* **, struct fd_set *** *fds* **);**

## Description

The ***AN_FD_ISSET** (3)* function tests if an Antinat socket is in a set of file descriptors. This set of file descriptors can be used with **select** . To set or unset an Antinat handle from a set of file descriptors, use the ***[an_fd_clr](https://linux.die.net/man/3/an_fd_clr)** (3)* or ***[an_fd_set](https://linux.die.net/man/3/an_fd_set)** (3)* functions. This function should be considered equivalent to the **FD_ISSET** macro in your sockets library, except that it is for use with proxy-capable sockets.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

*fds* is an fd_set socket structure. Consult your platform's documentation for the **select** function for more information about this structure. It will contain a list of file descriptors suitable for use with the **select** call.

## Return Value

On most platforms, the return value will be zero to indicate that the connection handle is not part of the socket set, and nonzero otherwise.

## Errors

There is no error return.

## See Also

**select** , ***[an_fd_clr](https://linux.die.net/man/3/an_fd_clr)** (3)* , ***[an_fd_set](https://linux.die.net/man/3/an_fd_set)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>