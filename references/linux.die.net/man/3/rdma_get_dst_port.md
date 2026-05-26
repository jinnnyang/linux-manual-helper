---
title: rdma_get_dst_port(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_get_dst_port"
---

# rdma_get_dst_port(3) - Linux man page

## Name

rdma_get_dst_port - Returns the remote port number of a bound rdma_cm_id.

## Synopsis

**#include <rdma/rdma_cma.h>**

**uint16_t rdma_get_dst_port (struct rdma_cm_id *** *id* **);**

## Arguments

id
: RDMA identifier.

## Description

Returns the remote port number for an rdma_cm_id that has been bound to a remote address.

## Return Value

Returns the 16-bit port identifier associated with the peer endpoint. If the rdma_cm_id is not connected, the returned value is 0.

## See Also

***[rdma_connect](https://linux.die.net/man/3/rdma_connect)** (3)* , ***[rdma_accept](https://linux.die.net/man/3/rdma_accept)** (3)* , ***[rdma_get_cm_event](https://linux.die.net/man/3/rdma_get_cm_event)** (3)* , ***[rdma_get_src_port](https://linux.die.net/man/3/rdma_get_src_port)** (3)* , ***[rdma_get_local_addr](https://linux.die.net/man/3/rdma_get_local_addr)** (3)* , ***[rdma_get_peer_addr](https://linux.die.net/man/3/rdma_get_peer_addr)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7), **[rdma_resolve_addr](https://linux.die.net/man/3/rdma_resolve_addr)** (3)