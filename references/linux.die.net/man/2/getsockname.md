---
title: "getsockname(2): socket name - Linux man page"
source: "https://linux.die.net/man/2/getsockname"
---

# getsockname(2) - Linux man page

## Name

getsockname - get socket name

## Synopsis

```
#include <sys/socket.h>
int getsockname(int sockfd, struct sockaddr *addrsocklen_t *" addrlen );
```

## Description

**getsockname** () returns the current address to which the socket *sockfd* is bound, in the buffer pointed to by *addr* . The *addrlen* argument should be initialized to indicate the amount of space (in bytes) pointed to by *addr* . On return it contains the actual size of the socket address.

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

**ENOTSOCK**
: The argument *sockfd* is a file, not a socket.

## Conforming to

SVr4, 4.4BSD (the **getsockname** () function call appeared in 4.2BSD), POSIX.1-2001.

## Notes

The third argument of **getsockname** () is in reality an *int ** (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also ***[accept](https://linux.die.net/man/2/accept)** (2)* .

## See Also

***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[getifaddrs](https://linux.die.net/man/3/getifaddrs)** (3)* , ***[ip](https://linux.die.net/man/7/ip)** (7)* , ***[socket](https://linux.die.net/man/7/socket)** (7)* , ***[unix](https://linux.die.net/man/7/unix)** (7)*

## Referenced By

**[bindresvport](https://linux.die.net/man/3/bindresvport)** (3), **[connect](https://linux.die.net/man/2/connect)** (2), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_getsockname](https://linux.die.net/man/3/explain_getsockname)** (3), **[explain_getsockname_or_die](https://linux.die.net/man/3/explain_getsockname_or_die)** (3), **[getnameinfo](https://linux.die.net/man/3/getnameinfo)** (3), **[getpeereid](https://linux.die.net/man/3/getpeereid)** (3), **[getpeername](https://linux.die.net/man/2/getpeername)** (2), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[socketcall](https://linux.die.net/man/2/socketcall)** (2)