---
title: "setsockopt(2): get/set options on sockets - Linux man page"
source: "https://linux.die.net/man/2/setsockopt"
---

# setsockopt(2) - Linux man page

## Name

getsockopt, setsockopt - get and set options on sockets

## Synopsis

```
#include <sys/types.h>          /* See NOTES */
#include <sys/socket.h>
int getsockopt(int sockfd, int level, int optname,               void *optval,
socklen_t *optlen);int setsockopt(int sockfd, int level, int optname,
             const void *optval, socklen_t optlen);
```

## Description

**getsockopt** () and **setsockopt** () manipulate options for the socket referred to by the file descriptor *sockfd* . Options may exist at multiple protocol levels; they are always present at the uppermost socket level.

When manipulating socket options, the level at which the option resides and the name of the option must be specified. To manipulate options at the sockets API level, *level* is specified as **SOL_SOCKET** . To manipulate options at any other level the protocol number of the appropriate protocol controlling the option is supplied. For example, to indicate that an option is to be interpreted by the **TCP** protocol, *level* should be set to the protocol number of **TCP** ; see ***[getprotoent](https://linux.die.net/man/3/getprotoent)** (3)* .

The arguments *optval* and *optlen* are used to access option values for **setsockopt** (). For **getsockopt** () they identify a buffer in which the value for the requested **option** (s) are to be returned. For **getsockopt** (), *optlen* is a value-result argument, initially containing the size of the buffer pointed to by *optval* , and modified on return to indicate the actual size of the value returned. If no option value is to be supplied or returned, *optval* may be NULL.

*Optname* and any specified options are passed uninterpreted to the appropriate protocol module for interpretation. The include file *<[sys/socket.h](https://linux.die.net/include/sys/socket.h)>* contains definitions for socket level options, described below. Options at other protocol levels vary in format and name; consult the appropriate entries in section 4 of the manual.

Most socket-level options utilize an *int* argument for *optval* . For **setsockopt** (), the argument should be nonzero to enable a boolean option, or zero if the option is to be disabled.

For a description of the available socket options see ***[socket](https://linux.die.net/man/7/socket)** (7)* and the appropriate protocol man pages.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EBADF**
: The argument *sockfd* is not a valid descriptor.

**EFAULT**
: The address pointed to by *optval* is not in a valid part of the process address space. For **getsockopt** (), this error may also be returned if *optlen* is not in a valid part of the process address space.

**EINVAL**
: *optlen* invalid in **setsockopt** (). In some cases this error can also occur for an invalid value in *optval* (e.g., for the **IP_ADD_MEMBERSHIP** option described in ***[ip](https://linux.die.net/man/7/ip)** (7)* ).

**ENOPROTOOPT**
: The option is unknown at the level indicated.

**ENOTSOCK**
: The argument *sockfd* is a file, not a socket.

## Conforming to

SVr4, 4.4BSD (these system calls first appeared in 4.2BSD), POSIX.1-2001.

## Notes

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

The *optlen* argument of **getsockopt** () and **setsockopt** () is in reality an *int [*]* (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also ***[accept](https://linux.die.net/man/2/accept)** (2)* .

## Bugs

Several of the socket options should be handled at lower levels of the system.

## See Also

***[ioctl](https://linux.die.net/man/2/ioctl)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[getprotoent](https://linux.die.net/man/3/getprotoent)** (3)* , ***[protocols](https://linux.die.net/man/5/protocols)** (5)* , ***[socket](https://linux.die.net/man/7/socket)** (7)* , ***[tcp](https://linux.die.net/man/7/tcp)** (7)* , ***[unix](https://linux.die.net/man/7/unix)** (7)*

## Referenced By

**[capabilities](https://linux.die.net/man/7/capabilities)** (7), **[curl_easy_setopt](https://linux.die.net/man/3/curl_easy_setopt)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_setsockopt](https://linux.die.net/man/3/explain_setsockopt)** (3), **[explain_setsockopt_or_die](https://linux.die.net/man/3/explain_setsockopt_or_die)** (3), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[inndstart](https://linux.die.net/man/8/inndstart)** (8), **[ipv6](https://linux.die.net/man/7/ipv6)** (7), **[irda](https://linux.die.net/man/7/irda)** (7), **[packet](https://linux.die.net/man/7/packet)** (7), **[ping_setopt](https://linux.die.net/man/3/ping_setopt)** (3), **[raw](https://linux.die.net/man/7/raw)** (7), **[rds](https://linux.die.net/man/7/rds)** (7), **[rds-rdma](https://linux.die.net/man/7/rds-rdma)** (7), **[rlogin](https://linux.die.net/man/1/rlogin)** (1), **[rsh](https://linux.die.net/man/1/rsh)** (1), **[sctp](https://linux.die.net/man/7/sctp)** (7), **[signal](https://linux.die.net/man/7/signal)** (7), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[udp](https://linux.die.net/man/7/udp)** (7), **[udplite](https://linux.die.net/man/7/udplite)** (7), **[varnishd](https://linux.die.net/man/1/varnishd)** (1), **[x25](https://linux.die.net/man/7/x25)** (7)