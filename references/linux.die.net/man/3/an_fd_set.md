---
title: an_fd_set(3) - Linux man page
source: "https://linux.die.net/man/3/an_fd_set"
---

# an_fd_set(3) - Linux man page

## Name

AN_FD_SET - place an Antinat connection handle into a socket set.

## Synopsis

**#include <antinat.h>**

**int AN_FD_SET(ANCONN** *s* **, struct fd_set *** *fds* **, int** *top* **);**

## Description

The ***AN_FD_SET** (3)* function inserts an Antinat socket into a set of file descriptors. This set of file descriptors can be used with **select** . Use the ***[an_fd_isset](https://linux.die.net/man/3/an_fd_isset)** (3)* function to determine if a file descriptor is in the set, or ***[an_fd_clr](https://linux.die.net/man/3/an_fd_clr)** (3)* to remove the file descriptor from the set. This function should be considered equivalent to the ***[fd_set](https://linux.die.net/man/3/fd_set)** (3)* macro in your sockets library, except that it is for use with proxy-capable sockets, and supports an extension for determining the highest numbered file descriptor.

*s* is a socket previously created with ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)* .

*fds* is an fd_set socket structure. Consult your platform's documentation for the **select** function for more information about this structure. It will contain a list of file descriptors suitable for use with the **select** call.

*top* is the previous highest numbered file descriptor. Select requires the highest numbered file descriptor in a set. The highest numbered file descriptor will be returned, and this may be larger than the top value if required to accommodate the freshly inserted file descriptor.

## Return Value

The return value is the highest numbered file descriptor in the set. This value is required by **select** .

## Errors

There is no error return.

## See Also

**select** , ***[an_fd_clr](https://linux.die.net/man/3/an_fd_clr)** (3)* , ***[an_fd_isset](https://linux.die.net/man/3/an_fd_isset)** (3)* , ***[an_new_connection](https://linux.die.net/man/3/an_new_connection)** (3)*

## Author

Malcolm Smith <[malxau@users.sourceforge.net](mailto:malxau@users.sourceforge.net)>