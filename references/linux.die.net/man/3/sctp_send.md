---
title: "sctp_send(3): Send message from SCTP socket - Linux man page"
source: "https://linux.die.net/man/3/sctp_send"
---

# sctp_send(3) - Linux man page

## Name

sctp_send - Send a message from a SCTP socket.

## Synopsis

```
#include <sys/types.h>#include <sys/socket.h>#include <netinet/sctp.h>
int sctp_send(int sd, const void * msg, size_t len,                 const
struct sctp_sndrcvinfo *sinfo,                 uint32_t flags);
```

## Description

**sctp_send** is a wrapper library function that can be used to send a message from a socket without the use of the CMSG header structures. *sd* is the socket descriptor from which the message pointed to by *msg* of length *len* is sent. *sinfo* is a pointer to a sctp_sndrcvinfo structure. *flags* parameter is composed of a bitwise OR of the flags that can be be passed as the 3rd argument of a standard sendmsg() call.

## Return Value

On success, **sctp_sendmsg** returns the number of bytes sent or -1 if an error occurred.

## See Also

***[sctp](https://linux.die.net/man/7/sctp)** (7) **[sctp_bindx](https://linux.die.net/man/3/sctp_bindx)** (3)* , ***[sctp_recvmsg](https://linux.die.net/man/3/sctp_recvmsg)** (3)* , ***[sctp_peeloff](https://linux.die.net/man/3/sctp_peeloff)** (3)* , ***[sctp_getpaddrs](https://linux.die.net/man/3/sctp_getpaddrs)** (3)* , ***[sctp_getladdrs](https://linux.die.net/man/3/sctp_getladdrs)** (3)* , ***[sctp_opt_info](https://linux.die.net/man/3/sctp_opt_info)** (3)* , ***[sctp_sendmsg](https://linux.die.net/man/3/sctp_sendmsg)** (3)*

## Referenced By

**[sctp_connectx](https://linux.die.net/man/3/sctp_connectx)** (3)