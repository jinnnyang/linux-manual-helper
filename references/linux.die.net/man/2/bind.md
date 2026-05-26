---
title: "bind(2): bind name to socket - Linux man page"
source: "https://linux.die.net/man/2/bind"
---

# bind(2) - Linux man page

## Name

bind - bind a name to a socket

## Synopsis

```
#include <sys/types.h>           /* See NOTES */
 #include <sys/socket.h>

int bind(int   sockfd  , const struct sockaddr *  addr  ,
         socklen_t   addrlen  );
```

## Description

When a socket is created with **[socket](https://linux.die.net/man/2/socket)** (2), it exists in a name space (address family) but has no address assigned to it. **bind** () assigns the address specified by *addr* to the socket referred to by the file descriptor *sockfd* . *addrlen* specifies the size, in bytes, of the address structure pointed to by *addr* . Traditionally, this operation is called "assigning a name to a socket".

It is normally necessary to assign a local address using **bind** () before a **SOCK_STREAM** socket may receive connections (see **[accept](https://linux.die.net/man/2/accept)** (2)).

The rules used in name binding vary between address families. Consult the manual entries in Section 7 for detailed information. For **AF_INET** see **[ip](https://linux.die.net/man/7/ip)** (7), for **AF_INET6** see **[ipv6](https://linux.die.net/man/7/ipv6)** (7), for **AF_UNIX** see **[unix](https://linux.die.net/man/7/unix)** (7), for **AF_APPLETALK** see **[ddp](https://linux.die.net/man/7/ddp)** (7), for **AF_PACKET** see **[packet](https://linux.die.net/man/7/packet)** (7), for **AF_X25** see **[x25](https://linux.die.net/man/7/x25)** (7) and for **AF_NETLINK** see **[netlink](https://linux.die.net/man/7/netlink)** (7).

The actual structure passed for the *addr* argument will depend on the address family. The *sockaddr* structure is defined as something like:

: 
  ```
  struct sockaddr {
      sa_family_t sa_family;
      char        sa_data[14];
  }
  ```

The only purpose of this structure is to cast the structure pointer passed in *addr* in order to avoid compiler warnings. See EXAMPLE below.

## Return Value

On success, zero is returned. On error, -1 is returned, and *errno* is set appropriately.

## Errors

**EACCES**

The address is protected, and the user is not the superuser.
**EADDRINUSE**
: The given address is already in use.

**EBADF**

*sockfd* is not a valid descriptor.

**EINVAL**

The socket is already bound to an address.
**ENOTSOCK**
: *sockfd* is a descriptor for a file, not a socket.

The following errors are specific to UNIX domain ( **AF_UNIX** ) sockets:
**EACCES**

Search permission is denied on a component of the path prefix. (See also **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7).)
**EADDRNOTAVAIL**
: A nonexistent interface was requested or the requested address was not local.

**EFAULT**

*addr* points outside the user's accessible address space.

**EINVAL**

The *addrlen* is wrong, or the socket was not in the **AF_UNIX** family.

**ELOOP**

Too many symbolic links were encountered in resolving *addr* .
**ENAMETOOLONG**
: *addr* is too long.

**ENOENT**

The file does not exist.

**ENOMEM**

Insufficient kernel memory was available.
**ENOTDIR**
: A component of the path prefix is not a directory.

**EROFS**

The socket inode would reside on a read-only file system.

## Conforming To

SVr4, 4.4BSD, POSIX.1-2001 ( **bind** () first appeared in 4.2BSD).

## Notes

POSIX.1-2001 does not require the inclusion of *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , and this header file is not required on Linux. However, some historical (BSD) implementations required this header file, and portable applications are probably wise to include it.

The third argument of **bind** () is in reality an *int* (and this is what 4.x BSD and libc4 and libc5 have). Some POSIX confusion resulted in the present *socklen_t* , also used by glibc. See also **[accept](https://linux.die.net/man/2/accept)** (2).

## Bugs

The transparent proxy options are not described.

## Example

An example of the use of **bind** () with Internet domain sockets can be found in **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3).

The following example shows how to bind a stream socket in the UNIX ( **AF_UNIX** ) domain, and accept connections:

```
#include <sys/socket.h>
#include <sys/un.h>
#include <stdlib.h>
#include <stdio.h>
#include <string.h>

#define MY_SOCK_PATH "/somepath"
#define LISTEN_BACKLOG 50

#define handle_error(msg) \
    do { perror(msg); exit(EXIT_FAILURE); } while (0)

int
main(int argc, char *argv[])
{
    int sfd, cfd;
    struct sockaddr_un my_addr, peer_addr;
    socklen_t peer_addr_size;

   sfd = socket(AF_UNIX, SOCK_STREAM, 0);
    if (sfd == -1)
        handle_error("socket");

   memset(&my_addr, 0, sizeof(struct sockaddr_un));
                        /* Clear structure */
    my_addr.sun_family = AF_UNIX;
    strncpy(my_addr.sun_path, MY_SOCK_PATH,
            sizeof(my_addr.sun_path) - 1);

   if (bind(sfd, (struct sockaddr *) &my_addr,
            sizeof(struct sockaddr_un)) == -1)
        handle_error("bind");

   if (listen(sfd, LISTEN_BACKLOG) == -1)
        handle_error("listen");

   /* Now we can accept incoming connections one
       at a time using  accept (2) */

   peer_addr_size = sizeof(struct sockaddr_un);
    cfd = accept(sfd, (struct sockaddr *) &peer_addr,
                 &peer_addr_size);
    if (cfd == -1)
        handle_error("accept");

   /* Code to deal with incoming  connection (s)... */

   /* When no longer required, the socket pathname, MY_SOCK_PATH
       should be deleted using  unlink (2) or  remove (3) */
}
```

## See Also

**[accept](https://linux.die.net/man/2/accept)** (2), **[connect](https://linux.die.net/man/2/connect)** (2), **[getsockname](https://linux.die.net/man/2/getsockname)** (2), **[listen](https://linux.die.net/man/2/listen)** (2), **[socket](https://linux.die.net/man/2/socket)** (2), **[getaddrinfo](https://linux.die.net/man/3/getaddrinfo)** (3), **[getifaddrs](https://linux.die.net/man/3/getifaddrs)** (3), **[ip](https://linux.die.net/man/7/ip)** (7), **[ipv6](https://linux.die.net/man/7/ipv6)** (7), **[path_resolution](https://linux.die.net/man/7/path_resolution)** (7), **[socket](https://linux.die.net/man/7/socket)** (7), **[unix](https://linux.die.net/man/7/unix)** (7)

## Referenced By

**[accept4](https://linux.die.net/man/2/accept4)** (2), **[bindresvport](https://linux.die.net/man/3/bindresvport)** (3), **[dircproxy](https://linux.die.net/man/1/dircproxy)** (1), **[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_bind](https://linux.die.net/man/3/explain_bind)** (3), **[explain_bind_or_die](https://linux.die.net/man/3/explain_bind_or_die)** (3), **[getpeername](https://linux.die.net/man/2/getpeername)** (2), **[if_nameindex](https://linux.die.net/man/3/if_nameindex)** (3), **[lwres_getaddrinfo](https://linux.die.net/man/3/lwres_getaddrinfo)** (3), **[named](https://linux.die.net/man/8/named)** (8), **[raw](https://linux.die.net/man/7/raw)** (7), **[rds](https://linux.die.net/man/7/rds)** (7), **[sctp](https://linux.die.net/man/7/sctp)** (7), **[sctp_bindx](https://linux.die.net/man/3/sctp_bindx)** (3), **[services](https://linux.die.net/man/5/services)** (5), **[socketcall](https://linux.die.net/man/2/socketcall)** (2), **[strobe](https://linux.die.net/man/1/strobe)** (1), **[tcp](https://linux.die.net/man/7/tcp)** (7), **[tcptraceroute](https://linux.die.net/man/1/tcptraceroute)** (1), **[telnet](https://linux.die.net/man/1/telnet)** (1), **[udp](https://linux.die.net/man/7/udp)** (7)