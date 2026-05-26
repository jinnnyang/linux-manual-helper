---
title: "socketpair(2): create pair of connected sockets - Linux man page"
source: "https://linux.die.net/man/2/socketpair"
---

# socketpair(2) - Linux man page

## Name

socketpair - create a pair of connected sockets

## Synopsis

**#include <[sys/types.h](https://linux.die.net/include/sys/types.h)>** /* See NOTES */  
**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>**

**int socketpair(int** *domain* **, int** *type* **, int** *protocolint " sv [2]);*

## *Description*

*The **socketpair** () call creates an unnamed pair of connected sockets in the specified domain, of the specified type, and using the optionally specified protocol. For further details of these arguments, see **[socket](https://linux.die.net/man/2/socket)** (2).*

The descriptors used in referencing the new sockets are returned in *sv* [0] and *sv* [1]. The two sockets are indistinguishable.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EAFNOSUPPORT**
: The specified address family is not supported on this machine.

**EFAULT**
: The address *sv* does not specify a valid part of the process address space.

**EMFILE**
: Too many descriptors are in use by this process.

**ENFILE**
: The system limit on the total number of open files has been reached.

**EOPNOTSUPP**
: The specified protocol does not support creation of socket pairs.

**EPROTONOSUPPORT**
: The specified protocol is not supported on this machine.

## Conforming to

4.4BSD, POSIX.1-2001. The **socketpair** () function call appeared in 4.2BSD. It is generally portable to/from non-BSD systems supporting clones of the BSD socket layer (including System V variants).

## Notes

On Linux, the only supported domain for this call is **AF_UNIX** (or synonymously, **AF_LOCAL** ). (Most implementations have the same restriction.)

Since Linux 2.6.27, **socketpair** () supports the **SOCK_NONBLOCK** and **SOCK_CLOEXEC** flags described in ***[socket](https://linux.die.net/man/2/socket)** (2)* .

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

## See Also

***[pipe](https://linux.die.net/man/2/pipe)** (2)* , ***[read](https://linux.die.net/man/2/read)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[socket](https://linux.die.net/man/7/socket)** (7)* , ***[unix](https://linux.die.net/man/7/unix)** (7)*

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_socketpair](https://linux.die.net/man/3/explain_socketpair)** (3), **[explain_socketpair_or_die](https://linux.die.net/man/3/explain_socketpair_or_die)** (3), **[fifo](https://linux.die.net/man/4/fifo)** (4), **[fifo](https://linux.die.net/man/7/fifo)** (7), **[nal_connection_new](https://linux.die.net/man/2/nal_connection_new)** (2), **[pipe](https://linux.die.net/man/7/pipe)** (7), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[x11vnc](https://linux.die.net/man/1/x11vnc)** (1)