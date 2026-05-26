---
title: "listen(2): listen for connections on socket - Linux man page"
source: "https://linux.die.net/man/2/listen"
---

# listen(2) - Linux man page

## Name

listen - listen for connections on a socket

## Synopsis

```
#include <sys/types.h>          /* See NOTES */
#include <sys/socket.h>
int listen(int sockfd, int backlog);
```

## Description

**listen** () marks the socket referred to by *sockfd* as a passive socket, that is, as a socket that will be used to accept incoming connection requests using ***[accept](https://linux.die.net/man/2/accept)** (2)* .

The *sockfd* argument is a file descriptor that refers to a socket of type **SOCK_STREAM** or **SOCK_SEQPACKET** .

The *backlog* argument defines the maximum length to which the queue of pending connections for *sockfd* may grow. If a connection request arrives when the queue is full, the client may receive an error with an indication of **ECONNREFUSED** or, if the underlying protocol supports retransmission, the request may be ignored so that a later reattempt at connection succeeds.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EADDRINUSE**
: Another socket is already listening on the same port.

**EBADF**
: The argument *sockfd* is not a valid descriptor.

**ENOTSOCK**
: The argument *sockfd* is not a socket.

**EOPNOTSUPP**
: The socket is not of a type that supports the **listen** () operation.

## Conforming to

4.4BSD, POSIX.1-2001. The **listen** () function call first appeared in 4.2BSD.

## Notes

To accept connections, the following steps are performed:

> 1.
> : A socket is created with ***[socket](https://linux.die.net/man/2/socket)** (2)* .
> 
> 2.
> : The socket is bound to a local address using ***[bind](https://linux.die.net/man/2/bind)** (2)* , so that other sockets may be ***[connect](https://linux.die.net/man/2/connect)** (2)* ed to it.
> 
> 3.
> : A willingness to accept incoming connections and a queue limit for incoming connections are specified with **listen** ().
> 
> 4.
> : Connections are accepted with ***[accept](https://linux.die.net/man/2/accept)** (2)* .

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

The behavior of the *backlog* argument on TCP sockets changed with Linux 2.2. Now it specifies the queue length for *completely* established sockets waiting to be accepted, instead of the number of incomplete connection requests. The maximum length of the queue for incomplete sockets can be set using */proc/sys/net/ipv4/tcp_max_syn_backlog* . When syncookies are enabled there is no logical maximum length and this setting is ignored. See ***[tcp](https://linux.die.net/man/7/tcp)** (7)* for more information.

If the *backlog* argument is greater than the value in */proc/sys/net/core/somaxconn* , then it is silently truncated to that value; the default value in this file is 128. In kernels before 2.4.25, this limit was a hard coded value, **SOMAXCONN** , with the value 128.

## Example

See ***[bind](https://linux.die.net/man/2/bind)** (2)* .

## See Also

***[accept](https://linux.die.net/man/2/accept)** (2)* , ***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[connect](https://linux.die.net/man/2/connect)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[socket](https://linux.die.net/man/7/socket)** (7)*

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[cyrus-master](https://linux.die.net/man/8/cyrus-master)** (8), **[dictd](https://linux.die.net/man/8/dictd)** (8), **[epoll](https://linux.die.net/man/4/epoll)** (4), **[epoll](https://linux.die.net/man/7/epoll)** (7), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_listen](https://linux.die.net/man/3/explain_listen)** (3), **[explain_listen_or_die](https://linux.die.net/man/3/explain_listen_or_die)** (3), **[getpeereid](https://linux.die.net/man/3/getpeereid)** (3), **[ip](https://linux.die.net/man/7/ip)** (7), **[mimedefang](https://linux.die.net/man/8/mimedefang)** (8), **[mimedefang-multiplexor](https://linux.die.net/man/8/mimedefang-multiplexor)** (8), **[proc](https://linux.die.net/man/5/proc)** (5), **[radmind](https://linux.die.net/man/8/radmind)** (8), **[rfc1213-mib](https://linux.die.net/man/7/rfc1213-mib)** (7), **[rpc_svc_create](https://linux.die.net/man/3/rpc_svc_create)** (3), **[sctp](https://linux.die.net/man/7/sctp)** (7), **[services](https://linux.die.net/man/5/services)** (5), **[smtp-sink](https://linux.die.net/man/1/smtp-sink)** (1), **[socketcall](https://linux.die.net/man/2/socketcall)** (2)