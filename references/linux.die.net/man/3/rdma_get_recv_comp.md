---
title: rdma_get_recv_comp(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_get_recv_comp"
---

# rdma_get_recv_comp(3) - Linux man page

## Name

rdma_get_recv_comp - retrieves a completed receive request.

## Synopsis

**#include <rdma/rdma_verbs.h>**

**int rdma_get_recv_comp (struct rdma_cm_id *** *id* **, struct ibv_wc *** *wc* **);**

## Arguments

id
: A reference to a communication identifier to check for completions.

wc
: A reference to a work completion structure to fill in.

## Description

Retrieves a completed work request for a receive operation. Information about the completed request is returned through the wc parameter, with the wr_id set to the context of the request. For details on the work completion structure, see ibv_poll_cq.

## Return Value

Returns the number of returned completions (0 or 1) on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.

## Notes

This calls polls the receive completion queue associated with an rdma_cm_id. If a completion is not found, the call blocks until a request completes. This call should only be used on rdma_cm_id's that do not share CQs with other rdma_cm_id's, and maintain separate CQs for sends and receive completions.

## See Also

***[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)* , ***[ibv_poll_cq](https://linux.die.net/man/3/ibv_poll_cq)** (3)* , ***[rdma_get_send_comp](https://linux.die.net/man/3/rdma_get_send_comp)** (3)* , ***[rdma_post_send](https://linux.die.net/man/3/rdma_post_send)** (3)* , ***[rdma_post_read](https://linux.die.net/man/3/rdma_post_read)** (3)* , ***[rdma_post_write](https://linux.die.net/man/3/rdma_post_write)** (3)*