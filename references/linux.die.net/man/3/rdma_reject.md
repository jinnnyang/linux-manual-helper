---
title: rdma_reject(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_reject"
---

# rdma_reject(3) - Linux man page

## Name

rdma_reject - Called to reject a connection request.

## Synopsis

**#include <rdma/rdma_cma.h>**

**int rdma_reject (struct rdma_cm_id *** *id* **, const void *** *private_data* **, uint8_t** *private_data_len* **);**

## Arguments

id
: Connection identifier associated with the request.

private_data
: Optional private data to send with the reject message.

private_data_len
: Specifies the size of the user-controlled data buffer. Note that the actual amount of data transferred to the remote side is transport dependent and may be larger than that requested.

## Description

Called from the listening side to reject a connection or datagram service lookup request.

## Return Value

Returns 0 on success, or -1 on error. If an error occurs, errno will be set to indicate the failure reason.

## Notes

After receiving a connection request event, a user may call rdma_reject to reject the request. If the underlying RDMA transport supports private data in the reject message, the specified data will be passed to the remote side.

## See Also

***[rdma_listen](https://linux.die.net/man/3/rdma_listen)** (3)* , ***[rdma_accept](https://linux.die.net/man/3/rdma_accept)** (3)* , ***[rdma_get_cm_event](https://linux.die.net/man/3/rdma_get_cm_event)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7), **[rdma_get_request](https://linux.die.net/man/3/rdma_get_request)** (3)