---
title: rdma_event_str(3) - Linux man page
source: "https://linux.die.net/man/3/rdma_event_str"
---

# rdma_event_str(3) - Linux man page

## Name

rdma_event_str - Returns a string representation of an rdma cm event.

## Synopsis

**#include <rdma/rdma_cma.h>**

**char * rdma_event_str (** *enum* **rdma_cm_event_type** *event* **);"**

## Arguments

event
: Asynchronous event.

## Description

Returns a string representation of an asynchronous event.

## Return Value

Returns a pointer to a static character string corresponding to the event.

## See Also

***[rdma_get_cm_event](https://linux.die.net/man/3/rdma_get_cm_event)** (3)*

## Referenced By

**[rdma_cm](https://linux.die.net/man/7/rdma_cm)** (7)