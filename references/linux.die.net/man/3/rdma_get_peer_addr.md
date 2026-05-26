---
title: rdma_get_peer_addr(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_get_peer_addr"
---

# rdma_get_peer_addr(3) - Linux man page

## Name

rdma_get_peer_addr - Returns the remote IP address of a bound rdma_cm_id.

## Synopsis

**#include <rdma/rdma_cma.h>**

**struct sockaddr * rdma_get_peer_addr (struct rdma_cm_id *** *id* **);**

## Arguments

id
: RDMA identifier.

## Description

Returns the remote IP address associated with an rdma_cm_id.

## Return Value

Returns a pointer to the sockaddr address of the connected peer. If the rdma_cm_id is not connected, the contents of the sockaddr structure will be set to all zeroes.

## See Also

***[rdma_resolve_addr](https://linux.die.net/man/3/rdma_resolve_addr)** (3)* , ***[rdma_get_src_port](https://linux.die.net/man/3/rdma_get_src_port)** (3)* , ***[rdma_get_dst_port](https://linux.die.net/man/3/rdma_get_dst_port)** (3)* , ***[rdma_get_local_addr](https://linux.die.net/man/3/rdma_get_local_addr)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)