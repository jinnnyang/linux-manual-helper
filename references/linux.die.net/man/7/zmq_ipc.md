---
title: zmq_ipc(7) - Linux man page
source: "https://linux.die.net/man/7/zmq_ipc"
---

# zmq_ipc(7) - Linux man page

## Name

zmq_ipc - 0MQ local inter-process communication transport

## Synopsis

The inter-process transport passes messages between local processes using a system-dependent IPC mechanism.

: 
  **Note**
  
  The inter-process transport is currently only implemented on operating systems that provide UNIX domain sockets.

## Addressing

A 0MQ endpoint is a string consisting of a *transport* :// followed by an *address* . The *transport* specifies the underlying protocol to use. The *address* specifies the transport-specific address to connect to.

For the inter-process transport, the transport is ipc, and the meaning of the *address* part is defined below.

**Binding a socket**

When binding a *socket* to a local address using *zmq_bind()* with the *ipc* transport, the *endpoint* shall be interpreted as an arbitrary string identifying the *pathname* to create. The *pathname* must be unique within the operating system namespace used by the *ipc* implementation, and must fulfill any restrictions placed by the operating system on the format and length of a *pathname* .

When the address is *, *zmq_bind()* shall generate a unique temporary pathname. The caller should retrieve this pathname using the ZMQ_LAST_ENDPOINT socket option. See **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3) for details.
: 
  **Note**
  
  any existing binding to the same endpoint shall be overridden. In this behavior, the *ipc* transport is not consistent with the *tcp* or *inproc* transports.

**Connecting a socket**

When connecting a *socket* to a peer address using *zmq_connect()* with the *ipc* transport, the *endpoint* shall be interpreted as an arbitrary string identifying the *pathname* to connect to. The *pathname* must have been previously created within the operating system namespace by assigning it to a *socket* with *zmq_bind()* .

## Examples

**Assigning a local address to a socket** .

: 
  ```
  //  Assign the pathname "/tmp/feeds/0"
  rc = zmq_bind(socket, "ipc:///tmp/feeds/0");
  assert (rc == 0);
  ```

**Connecting a socket** .
: 
  ```
  //  Connect to the pathname "/tmp/feeds/0"
  rc = zmq_connect(socket, "ipc:///tmp/feeds/0");
  assert (rc == 0);
  ```

## See Also

**[zmq_bind](https://linux.die.net/man/3/zmq_bind)** (3) **[zmq_connect](https://linux.die.net/man/3/zmq_connect)** (3) **[zmq_inproc](https://linux.die.net/man/7/zmq_inproc)** (7) **[zmq_tcp](https://linux.die.net/man/7/zmq_tcp)** (7) **[zmq_pgm](https://linux.die.net/man/7/zmq_pgm)** (7) **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [1] >, Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [2] > and Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [3] >.

## Notes

1.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

2.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

3.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)