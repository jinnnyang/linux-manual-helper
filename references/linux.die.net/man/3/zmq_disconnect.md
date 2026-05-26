---
title: "zmq_disconnect(3): Disconnect socket - Linux man page"
source: "https://linux.die.net/man/3/zmq_disconnect"
---

# zmq_disconnect(3) - Linux man page

## Name

zmq_disconnect - Disconnect a socket

## Synopsis

int zmq_disconnect (void **socket* , const char **endpoint* );

## Description

The *zmq_disconnect()* function shall disconnect a socket specified by the *socket* argument from the endpoint specified by the *endpoint* argument.

The *endpoint* argument is as described in **[zmq_connect](https://linux.die.net/man/3/zmq_connect)** (3)

## Return Value

The *zmq_disconnect()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**EINVAL**

: The endpoint supplied is invalid.

**ETERM**
: The 0MQ *context* associated with the specified *socket* was terminated.

**ENOTSOCK**
: The provided *socket* was invalid.

## Example

**Connecting a subscriber socket to an in-process and a TCP transport** .

: 
  ```
  /* Create a ZMQ_SUB socket */
  void *socket = zmq_socket (context, ZMQ_SUB);
  assert (socket);
  /* Connect it to the host server001, port 5555 using a TCP transport */
  rc = zmq_connect (socket, "tcp://server001:5555");
  assert (rc == 0);
  /* Disconnect from the previously connected endpoint */
  rc = zmq_disconnect (socket, "tcp://server001:5555");
  assert (rc == 0);
  ```

## See Also

**[zmq_connect](https://linux.die.net/man/3/zmq_connect)** (3) **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] >, Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] > and Ian Barber < **[ian.barber@gmail.com](mailto:ian.barber@gmail.com)** [3] >

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)

3.

[ian.barber@gmail.com](mailto:ian.barber@gmail.com)
: [mailto:ian.barber@gmail.com](mailto:ian.barber@gmail.com)