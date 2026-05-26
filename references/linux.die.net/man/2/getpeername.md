---
title: "getpeername(2): name of connected peer socket - Linux man page"
source: "https://linux.die.net/man/2/getpeername"
---

# getpeername(2) - Linux man page

## Name

getpeername - get name of connected peer socket

## Synopsis

**#include <[sys/socket.h](https://linux.die.net/include/sys/socket.h)>**

**int getpeername(int** *sockfd* **, struct sockaddr *** *addr", socklen_t *" addrlen );*

## *Description*

***getpeername** () returns the address of the peer connected to the socket sockfd, in the buffer pointed to by addr. The addrlen argument should be initialized to indicate the amount of space pointed to by addr. On return it contains the actual size of the name returned (in bytes). The name is truncated if the buffer provided is too small.*

The returned address is truncated if the buffer provided is too small; in this case, *addrlen* will return a value greater than was supplied to the call.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: The argument *sockfd* is not a valid descriptor.

**EFAULT**
: The *addr* argument points to memory not in a valid part of the process address space.

**EINVAL**
: *addrlen* is invalid (e.g., is negative).

**ENOBUFS**
: Insufficient resources were available in the system to perform the operation.

**ENOTCONN**
: The socket is not connected.

**ENOTSOCK**
: The argument *sockfd* is a file, not a socket.

## Conforming to

SVr4, 4.4BSD (the **getpeername** () function call first appeared in 4.2BSD), POSIX.1-2001.

## Notes

The third argument of **getpeername** () is in reality an *int* * (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also ***[accept](https://linux.die.net/man/2/accept)** (2)* .

For stream sockets, once a ***[connect](https://linux.die.net/man/2/connect)** (2)* has been performed, either socket can call **getpeername** () to obtain the address of the peer socket. On the other hand, datagram sockets are connectionless. Calling ***[connect](https://linux.die.net/man/2/connect)** (2)* on a datagram socket merely sets the peer address for outgoing datagrams sent with ***[write](https://linux.die.net/man/2/write)** (2)* or ***[recv](https://linux.die.net/man/2/recv)** (2)* . The caller of ***[connect](https://linux.die.net/man/2/connect)** (2)* can use **getpeername** () to obtain the peer address that it earlier set for the socket. However, the peer socket is unaware of this information, and calling **getpeername** () on the peer socket will return no useful information (unless a ***[connect](https://linux.die.net/man/2/connect)** (2)* call was also executed on the peer). Note also that the receiver of a datagram can obtain the address of the sender when using ***[recvfrom](https://linux.die.net/man/2/recvfrom)** (2)* .

## See Also

***[accept](https://linux.die.net/man/2/accept)** (2)* , ***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[getsockname](https://linux.die.net/man/2/getsockname)** (2)* , ***[ip](https://linux.die.net/man/7/ip)** (7)* , ***[socket](https://linux.die.net/man/7/socket)** (7)* , ***[unix](https://linux.die.net/man/7/unix)** (7)*

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_getpeername](https://linux.die.net/man/3/explain_getpeername)** (3), **[explain_getpeername_or_die](https://linux.die.net/man/3/explain_getpeername_or_die)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[getpeereid](https://linux.die.net/man/3/getpeereid)** (3), **[socket](https://linux.die.net/man/2/socket)** (2), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[strobe](https://linux.die.net/man/1/strobe)** (1)