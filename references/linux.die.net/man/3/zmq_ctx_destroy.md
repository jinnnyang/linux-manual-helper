---
title: "zmq_ctx_destroy(3): destroy 0MQ context - Linux man page"
source: "https://linux.die.net/man/3/zmq_ctx_destroy"
---

# zmq_ctx_destroy(3) - Linux man page

## Name

zmq_ctx_destroy - destroy a 0MQ context

## Synopsis

**int zmq_ctx_destroy (void** **context* **);**

## Description

The *zmq_ctx_destroy()* function shall destroy the 0MQ context *context* .

Context termination is performed in the following steps:

: 1. Any blocking operations currently in progress on sockets open within *context* shall return immediately with an error code of ETERM. With the exception of *zmq_close()* , any further operations on sockets open within *context* shall fail with an error code of ETERM.
: 2. After interrupting all blocking calls, *zmq_ctx_destroy()* shall *block* until the following conditions are satisfied:
: • All sockets open within *context* have been closed with *zmq_close()* .
: • For each socket within *context* , all messages sent by the application with *zmq_send()* have either been physically transferred to a network peer, or the socket's linger period set with the *ZMQ_LINGER* socket option has expired.

For further details regarding socket linger behavior refer to the *ZMQ_LINGER* option in **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3).

This function replaces the deprecated function **[zmq_term](https://linux.die.net/man/3/zmq_term)** (3).

## Return Value

The *zmq_ctx_destroy()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**EFAULT**

: The provided *context* was invalid.

**EINTR**
: Termination was interrupted by a signal. It can be restarted if needed.

## See Also

**[zmq](https://linux.die.net/man/7/zmq)** (7) **[zmq_init](https://linux.die.net/man/3/zmq_init)** (3) **[zmq_close](https://linux.die.net/man/3/zmq_close)** (3) **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3)

## Authors

This 0MQ manual page was written by Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [1] >

## Notes

1.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

## Referenced By

**[zmq_ctx_new](https://linux.die.net/man/3/zmq_ctx_new)** (3)