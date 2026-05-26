---
title: rdma_get_src_port(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_get_src_port"
---

# rdma_get_src_port(3) - Linux man page

## Name

rdma_get_src_port - Returns the local port number of a bound rdma_cm_id.

## Synopsis

**#include <rdma/rdma_cma.h>**

**uint16_t rdma_get_src_port (struct rdma_cm_id *** *id* **);**

## Arguments

id
: RDMA identifier.

## Description

Returns the local port number for an rdma_cm_id that has been bound to a local address.

## Return Value

Returns the 16-bit port identifier associated with the local endpoint. If the rdma_cm_id is not bound to a port, the returned value is 0.

## See Also

***[rdma_bind_addr](https://linux.die.net/man/3/rdma_bind_addr)** (3)* , ***[rdma_resolve_addr](https://linux.die.net/man/3/rdma_resolve_addr)** (3)* , ***[rdma_get_dst_port](https://linux.die.net/man/3/rdma_get_dst_port)** (3)* , ***[rdma_get_local_addr](https://linux.die.net/man/3/rdma_get_local_addr)** (3)* , ***[rdma_get_peer_addr](https://linux.die.net/man/3/rdma_get_peer_addr)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)