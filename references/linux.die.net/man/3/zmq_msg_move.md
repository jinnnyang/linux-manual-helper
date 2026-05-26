---
title: zmq_msg_move(3) - Linux man page
source: "https://linux.die.net/man/3/zmq_msg_move"
---

# zmq_msg_move(3) - Linux man page

## Name

zmq_msg_move - move content of a message to another message

## Synopsis

**int zmq_msg_move (zmq_msg_t** **dest* **, zmq_msg_t** **src* **);**

## Description

The *zmq_msg_move()* function shall move the content of the message object referenced by *src* to the message object referenced by *dest* . No actual copying of message content is performed, *dest* is simply updated to reference the new content. *src* becomes an empty message after calling *zmq_msg_move()* . The original content of *dest* , if any, shall be released.

: 
  **Caution**
  
  Never access *zmq_msg_t* members directly, instead always use the *zmq_msg* family of functions.

## Return Value

The *zmq_msg_move()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**EFAULT**

: Invalid message.

## See Also

**[zmq_msg_copy](https://linux.die.net/man/3/zmq_msg_copy)** (3) **[zmq_msg_init](https://linux.die.net/man/3/zmq_msg_init)** (3) **[zmq_msg_init_size](https://linux.die.net/man/3/zmq_msg_init_size)** (3) **[zmq_msg_init_data](https://linux.die.net/man/3/zmq_msg_init_data)** (3) **[zmq_msg_close](https://linux.die.net/man/3/zmq_msg_close)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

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