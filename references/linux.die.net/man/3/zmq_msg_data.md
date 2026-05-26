---
title: "zmq_msg_data(3): pointer to message content - Linux man page"
source: "https://linux.die.net/man/3/zmq_msg_data"
---

# zmq_msg_data(3) - Linux man page

## Name

zmq_msg_data - retrieve pointer to message content

## Synopsis

**void *zmq_msg_data (zmq_msg_t** **msg* **);**

## Description

The *zmq_msg_data()* function shall return a pointer to the message content of the message object referenced by *msg* .

: 
  **Caution**
  
  Never access *zmq_msg_t* members directly, instead always use the *zmq_msg* family of functions.

## Return Value

Upon successful completion, *zmq_msg_data()* shall return a pointer to the message content.

## Errors

No errors are defined.

## See Also

**[zmq_msg_size](https://linux.die.net/man/3/zmq_msg_size)** (3) **[zmq_msg_init](https://linux.die.net/man/3/zmq_msg_init)** (3) **[zmq_msg_init_size](https://linux.die.net/man/3/zmq_msg_init_size)** (3) **[zmq_msg_init_data](https://linux.die.net/man/3/zmq_msg_init_data)** (3) **[zmq_msg_close](https://linux.die.net/man/3/zmq_msg_close)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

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

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7)