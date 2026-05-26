---
title: rdma_listen(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_listen"
---

# rdma_listen(3) - Linux man page

## Name

rdma_listen - Listen for incoming connection requests.

## Synopsis

**#include <rdma/rdma_cma.h>**

**int rdma_listen (struct rdma_cm_id *** *id* **, int** *backlog* **);**

## Arguments

id
: RDMA identifier.

backlog
: backlog of incoming connection requests.

## Description

Initiates a listen for incoming connection requests or datagram service lookup. The listen will be restricted to the locally bound source address.

## Return Value

Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.

## Notes

Users must have bound the rdma_cm_id to a local address by calling rdma_bind_addr before calling this routine. If the rdma_cm_id is bound to a specific IP address, the listen will be restricted to that address and the associated RDMA device. If the rdma_cm_id is bound to an RDMA port number only, the listen will occur across all RDMA devices.

## See Also

***[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)* , ***[rdma_bind_addr](https://linux.die.net/man/3/rdma_bind_addr)** (3)* , ***[rdma_connect](https://linux.die.net/man/3/rdma_connect)** (3)* , ***[rdma_accept](https://linux.die.net/man/3/rdma_accept)** (3)* , ***[rdma_reject](https://linux.die.net/man/3/rdma_reject)** (3)* , ***[rdma_get_cm_event](https://linux.die.net/man/3/rdma_get_cm_event)** (3)*

## Referenced By

**[rdma_create_ep](https://linux.die.net/man/3/rdma_create_ep)** (3), **[rdma_create_id](https://linux.die.net/man/3/rdma_create_id)** (3), **[rdma_disconnect](https://linux.die.net/man/3/rdma_disconnect)** (3), **[rdma_get_request](https://linux.die.net/man/3/rdma_get_request)** (3), **[rdma_notify](https://linux.die.net/man/3/rdma_notify)** (3)