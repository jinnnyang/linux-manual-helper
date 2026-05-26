---
title: "connect(2): initiate connection on socket - Linux man page"
source: "https://linux.die.net/man/2/connect"
---

# connect(2) - Linux man page

## Name

connect - initiate a connection on a socket

## Synopsis

```
#include <sys/types.h>          /* See NOTES */
#include <sys/socket.h>
int connect(int sockfd, const struct sockaddr *addr,            socklen_t
addrlen);
```

## Description

The **connect** () system call connects the socket referred to by the file descriptor *sockfd* to the address specified by *addr* . The *addrlen* argument specifies the size of *addr* . The format of the address in *addr* is determined by the address space of the socket *sockfd* ; see ***[socket](https://linux.die.net/man/2/socket)** (2)* for further details.

If the socket *sockfd* is of type **SOCK_DGRAM** then *addr* is the address to which datagrams are sent by default, and the only address from which datagrams are received. If the socket is of type **SOCK_STREAM** or **SOCK_SEQPACKET** , this call attempts to make a connection to the socket that is bound to the address specified by *addr* .

Generally, connection-based protocol sockets may successfully **connect** () only once; connectionless protocol sockets may use **connect** () multiple times to change their association. Connectionless sockets may dissolve the association by connecting to an address with the *sa_family* member of *sockaddr* set to **AF_UNSPEC** (supported on Linux since kernel 2.2).

## Return Value

If the connection or binding succeeds, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

The following are general socket errors only. There may be other domain-specific error codes.

**EACCES**
: For UNIX domain sockets, which are identified by pathname: Write permission is denied on the socket file, or search permission is denied for one of the directories in the path prefix. (See also ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)* .)

**EACCES** , **EPERM**
: The user tried to connect to a broadcast address without having the socket broadcast flag enabled or the connection request failed because of a local firewall rule.

**EADDRINUSE**
: Local address is already in use.

**EAFNOSUPPORT**
: The passed address didn't have the correct address family in its *sa_family* field.

**EAGAIN**
: No more free local ports or insufficient entries in the routing cache. For **AF_INET** see the description of */proc/sys/net/ipv4/ip_local_port_range **[ip](https://linux.die.net/man/7/ip)** (7)* for information on how to increase the number of local ports.

**EALREADY**
: The socket is nonblocking and a previous connection attempt has not yet been completed.

**EBADF**
: The file descriptor is not a valid index in the descriptor table.

**ECONNREFUSED**
: No-one listening on the remote address.

**EFAULT**
: The socket structure address is outside the user's address space.

**EINPROGRESS**
: The socket is nonblocking and the connection cannot be completed immediately. It is possible to ***[select](https://linux.die.net/man/2/select)** (2)* or ***[poll](https://linux.die.net/man/2/poll)** (2)* for completion by selecting the socket for writing. After ***[select](https://linux.die.net/man/2/select)** (2)* indicates writability, use ***[getsockopt](https://linux.die.net/man/2/getsockopt)** (2)* to read the **SO_ERROR** option at level **SOL_SOCKET** to determine whether **connect** () completed successfully ( **SO_ERROR** is zero) or unsuccessfully ( **SO_ERROR** is one of the usual error codes listed here, explaining the reason for the failure).

**EINTR**
: The system call was interrupted by a signal that was caught; see ***[signal](https://linux.die.net/man/7/signal)** (7)* .

**EISCONN**
: The socket is already connected.

**ENETUNREACH**
: Network is unreachable.

**ENOTSOCK**
: The file descriptor is not associated with a socket.

**ETIMEDOUT**
: Timeout while attempting connection. The server may be too busy to accept new connections. Note that for IP sockets the timeout may be very long when syncookies are enabled on the server.

## Conforming to

SVr4, 4.4BSD, (the **connect** () function first appeared in 4.2BSD), POSIX.1-2001.

## Notes

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

The third argument of **connect** () is in reality an *int* (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also ***[accept](https://linux.die.net/man/2/accept)** (2)* .

## Example

An example of the use of **connect** () is shown in ***[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3)* .

## See Also

***[accept](https://linux.die.net/man/2/accept)** (2)* , ***[bind](https://linux.die.net/man/2/bind)** (2)* , ***[getsockname](https://linux.die.net/man/2/getsockname)** (2)* , ***[listen](https://linux.die.net/man/2/listen)** (2)* , ***[socket](https://linux.die.net/man/2/socket)** (2)* , ***[path_resolution](https://linux.die.net/man/7/path_resolution)** (7)*

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[acpi_listen](https://linux.die.net/man/8/acpi_listen)** (8), **[acpid](https://linux.die.net/man/8/acpid)** (8), **[ddp](https://linux.die.net/man/7/ddp)** (7), **[ei_connect](https://linux.die.net/man/3/ei_connect)** (3), **[erl_connect](https://linux.die.net/man/3/erl_connect)** (3), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_connect](https://linux.die.net/man/3/explain_connect)** (3), **[explain_connect_or_die](https://linux.die.net/man/3/explain_connect_or_die)** (3), **[gen_sctp](https://linux.die.net/man/3/gen_sctp)** (3), **[getpeereid](https://linux.die.net/man/3/getpeereid)** (3), **[getpeername](https://linux.die.net/man/2/getpeername)** (2), **[ldap.conf](https://linux.die.net/man/5/ldap.conf)** (5), **[ldap_set_option](https://linux.die.net/man/3/ldap_set_option)** (3), **[lwres_getaddrinfo](https://linux.die.net/man/3/lwres_getaddrinfo)** (3), **[netlink](https://linux.die.net/man/7/netlink)** (7), **[packet](https://linux.die.net/man/7/packet)** (7), **[pmsocks](https://linux.die.net/man/1/pmsocks)** (1), **[pth](https://linux.die.net/man/3/pth)** (3), **[rds](https://linux.die.net/man/7/rds)** (7), **[recv](https://linux.die.net/man/2/recv)** (2), **[rpc_clnt_create](https://linux.die.net/man/3/rpc_clnt_create)** (3), **[rtime](https://linux.die.net/man/3/rtime)** (3), **[sctp](https://linux.die.net/man/7/sctp)** (7), **[select_tut](https://linux.die.net/man/2/select_tut)** (2), **[shutdown](https://linux.die.net/man/2/shutdown)** (2), **[slapd-ldap](https://linux.die.net/man/5/slapd-ldap)** (5), **[slapd-meta](https://linux.die.net/man/5/slapd-meta)** (5), **[socket](https://linux.die.net/man/7/socket)** (7), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[ssh-ldap.conf](https://linux.die.net/man/5/ssh-ldap.conf)** (5), **[sssd-ldap](https://linux.die.net/man/5/sssd-ldap)** (5), **[strobe](https://linux.die.net/man/1/strobe)** (1), **[tcp](https://linux.die.net/man/7/tcp)** (7), **[telnet](https://linux.die.net/man/1/telnet)** (1), **[traceroute](https://linux.die.net/man/8/traceroute)** (8), **[udp](https://linux.die.net/man/7/udp)** (7), **[unix](https://linux.die.net/man/7/unix)** (7), **[write](https://linux.die.net/man/2/write)** (2), **[xdm](https://linux.die.net/man/1/xdm)** (1)