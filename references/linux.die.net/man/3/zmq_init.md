---
title: "zmq_init(3): initialise 0MQ context - Linux man page"
source: "https://linux.die.net/man/3/zmq_init"
---

# zmq_init(3) - Linux man page

## Name

zmq_init - initialise 0MQ context

## Synopsis

**void *zmq_init (int** *io_threads* **);**

## Description

The *zmq_init()* function initialises a 0MQ *context* .

The *io_threads* argument specifies the size of the 0MQ thread pool to handle I/O operations. If your application is using only the *inproc* transport for messaging you may set this to zero, otherwise set it to at least one.

**Thread safety** . A 0MQ *context* is thread safe and may be shared among as many application threads as necessary, without any additional locking required on the part of the caller.

This function is deprecated by **[zmq_ctx_new](https://linux.die.net/man/3/zmq_ctx_new)** (3).

## Return Value

The *zmq_init()* function shall return an opaque handle to the initialised *context* if successful. Otherwise it shall return NULL and set *errno* to one of the values defined below.

## Errors

**EINVAL**

: An invalid number of *io_threads* was requested.

## See Also

**[zmq](https://linux.die.net/man/7/zmq)** (7) **[zmq_term](https://linux.die.net/man/3/zmq_term)** (3)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] > and Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] >.

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)

## Referenced By

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_ctx_destroy](https://linux.die.net/man/3/zmq_ctx_destroy)** (3), **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3), **[zmq_inproc](https://linux.die.net/man/7/zmq_inproc)** (7), **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3), **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3)