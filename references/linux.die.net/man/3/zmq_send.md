---
title: "zmq_send(3): send message part on socket - Linux man page"
source: "https://linux.die.net/man/3/zmq_send"
---

# zmq_send(3) - Linux man page

## Name

zmq_send - send a message part on a socket

## Synopsis

**int zmq_send (void** **socket* **, void** **buf* **, size_t** *len* **, int** *flags* **);**

## Description

The *zmq_send()* function shall queue a message created from the buffer referenced by the *buf* and *len* arguments. The *flags* argument is a combination of the flags defined below:

**ZMQ_DONTWAIT**

: Specifies that the operation should be performed in non-blocking mode. If the message cannot be queued on the *socket* , the *zmq_send()* function shall fail with *errno* set to EAGAIN.

**ZMQ_SNDMORE**
: Specifies that the message being sent is a multi-part message, and that further message parts are to follow. Refer to the section regarding multi-part messages below for a detailed description.
: 
  **Note**
  
  A successful invocation of *zmq_send()* does not indicate that the message has been transmitted to the network, only that it has been queued on the *socket* and 0MQ has assumed responsibility for the message.

**Multi-part messages**

A 0MQ message is composed of 1 or more message parts. 0MQ ensures atomic delivery of messages: peers shall receive either all *message parts* of a message or none at all. The total number of message parts is unlimited except by available memory.

An application that sends multi-part messages must use the *ZMQ_SNDMORE* flag when sending each message part except the final one.

## Return Value

The *zmq_send()* function shall return number of bytes in the message if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**EAGAIN**

: Non-blocking mode was requested and the message cannot be sent at the moment.

**ENOTSUP**
: The *zmq_send()* operation is not supported by this socket type.

**EFSM**
: The *zmq_send()* operation cannot be performed on this socket at the moment due to the socket not being in the appropriate state. This error may occur with socket types that switch between several states, such as ZMQ_REP. See the *messaging patterns* section of **[zmq_socket](https://linux.die.net/man/3/zmq_socket)** (3) for more information.

**ETERM**
: The 0MQ *context* associated with the specified *socket* was terminated.

**ENOTSOCK**
: The provided *socket* was invalid.

**EINTR**
: The operation was interrupted by delivery of a signal before the message was sent.

## Example

**Sending a multi-part message** .

: 
  ```
  /* Send a multi-part message consisting of three parts to socket */
  rc = zmq_send (socket, "ABC", 3, ZMQ_SNDMORE);
  assert (rc == 3);
  rc = zmq_send (socket, "DEFGH", 5, ZMQ_SNDMORE);
  assert (rc == 5);
  /* Final part; no more parts to follow */
  rc = zmq_send (socket, "JK", 2, 0);
  assert (rc == 2);
  ```

## See Also

**[zmq_sendmsg](https://linux.die.net/man/3/zmq_sendmsg)** (3) **[zmq_recv](https://linux.die.net/man/3/zmq_recv)** (3) **[zmq_recvmsg](https://linux.die.net/man/3/zmq_recvmsg)** (3) **zmq_socket** (7) **[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] > and Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] >, and Pieter Hintjens < **[ph@imatix.com](mailto:ph@imatix.com)** [3] >.

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)

3.

[ph@imatix.com](mailto:ph@imatix.com)
: [mailto:ph@imatix.com](mailto:ph@imatix.com)

## Referenced By

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_getsockopt](https://linux.die.net/man/3/zmq_getsockopt)** (3), **[zmq_msg_recv](https://linux.die.net/man/3/zmq_msg_recv)** (3), **[zmq_msg_send](https://linux.die.net/man/3/zmq_msg_send)** (3), **[zmq_poll](https://linux.die.net/man/3/zmq_poll)** (3), **[zmq_setsockopt](https://linux.die.net/man/3/zmq_setsockopt)** (3)