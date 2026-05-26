---
title: "zmq_close(3): close 0MQ socket - Linux man page"
source: "https://linux.die.net/man/3/zmq_close"
---

# zmq_close(3) - Linux man page

## Name

zmq_close - close 0MQ socket

## Synopsis

**int zmq_close (void** **socket* **);**

## Description

The *zmq_close()* function shall destroy the socket referenced by the *socket* argument. Any outstanding messages physically received from the network but not yet received by the application with *zmq_recv()* shall be discarded. The behaviour for discarding messages sent by the application with *zmq_send()* but not yet physically transferred to the network depends on the value of the *ZMQ_LINGER* socket option for the specified *socket* .

: 
  **Note**
  
  The default setting of *ZMQ_LINGER* does not discard unsent messages; this behaviour may cause the application to block when calling *zmq_term()* . For details refer to **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3) and **[zmq_term](https://linux.die.net/man/3/zmq_term)** (3).

## Return Value

The *zmq_close()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**ENOTSOCK**

: The provided *socket* was invalid.

## See Also

**[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) **[zmq_term](https://linux.die.net/man/3/zmq_term)** (3) **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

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

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_ctx_destroy](https://linux.die.net/man/3/zmq_ctx_destroy)** (3), **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3)