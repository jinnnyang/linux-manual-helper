---
title: "zmq_ctx_new(3): create new 0MQ context - Linux man page"
source: "https://linux.die.net/man/3/zmq_ctx_new"
---

# zmq_ctx_new(3) - Linux man page

## Name

zmq_ctx_new - create new 0MQ context

## Synopsis

**void *zmq_ctx_new ();**

## Description

The *zmq_ctx_new()* function creates a new 0MQ *context* .

This function replaces the deprecated function **[zmq_init](https://linux.die.net/man/3/zmq_init)** (3).

**Thread safety** . A 0MQ *context* is thread safe and may be shared among as many application threads as necessary, without any additional locking required on the part of the caller.

## Return Value

The *zmq_ctx_new()* function shall return an opaque handle to the newly created *context* if successful. Otherwise it shall return NULL and set *errno* to one of the values defined below.

## Errors

No error values are defined for this function.

## See Also

**[zmq](https://linux.die.net/man/7/zmq)** (7) **[zmq_ctx_set](https://linux.die.net/man/3/zmq_ctx_set)** (3) **[zmq_ctx_get](https://linux.die.net/man/3/zmq_ctx_get)** (3) **[zmq_ctx_destroy](https://linux.die.net/man/3/zmq_ctx_destroy)** (3)

## Authors

This 0MQ manual page was written by Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [1] >

## Notes

1.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)