---
title: "rdma_leave_multicast(3): Leaves multicast group - Linux man page"
source: "https://linux.die.net/man/3/rdma_leave_multicast"
---

# rdma_leave_multicast(3) - Linux man page

## Name

rdma_leave_multicast - Leaves a multicast group.

## Synopsis

**#include <rdma/rdma_cma.h>**

**int rdma_leave_multicast (struct rdma_cm_id *** *id* **, struct sockaddr *** *addr* **);**

## Arguments

id
: Communication identifier associated with the request.

addr
: Multicast address identifying the group to leave.

## Description

Leaves a multicast group and detaches an associated QP from the group.

## Return Value

Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.

## Notes

Calling this function before a group has been fully joined results in canceling the join operation. Users should be aware that messages received from the multicast group may stilled be queued for completion processing immediately after leaving a multicast group. Destroying an rdma_cm_id will automatically leave all multicast groups.

## See Also

***[rdma_join_multicast](https://linux.die.net/man/3/rdma_join_multicast)** (3)* , ***[rdma_destroy_qp](https://linux.die.net/man/3/rdma_destroy_qp)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)