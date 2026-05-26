---
title: zmq_msg_init_data(3) - Linux man page
source: "https://linux.die.net/man/3/zmq_msg_init_data"
---

# zmq_msg_init_data(3) - Linux man page

## Name

zmq_msg_init_data - initialise 0MQ message from a supplied buffer

## Synopsis

**typedef void (zmq_free_fn) (void** **data* **, void** **hint* **);**

**int zmq_msg_init_data (zmq_msg_t** **msg* **, void** **data* **, size_t** *size* **, zmq_free_fn** **ffn* **, void** **hint* **);**

## Description

The *zmq_msg_init_data()* function shall initialise the message object referenced by *msg* to represent the content referenced by the buffer located at address *data* , *size* bytes long. No copy of *data* shall be performed and 0MQ shall take ownership of the supplied buffer.

If provided, the deallocation function *ffn* shall be called once the data buffer is no longer required by 0MQ, with the *data* and *hint* arguments supplied to *zmq_msg_init_data()* .

: 
  **Caution**
  
  Never access *zmq_msg_t* members directly, instead always use the *zmq_msg* family of functions.
: 
  **Caution**
  
  The deallocation function *ffn* needs to be thread-safe, since it will be called from an arbitrary thread.
: 
  **Caution**
  
  The functions *zmq_msg_init()* , *zmq_msg_init_data()* and *zmq_msg_init_size()* are mutually exclusive. Never initialize the same *zmq_msg_t* twice.

## Return Value

The *zmq_msg_init_data()* function shall return zero if successful. Otherwise it shall return -1 and set *errno* to one of the values defined below.

## Errors

**ENOMEM**

: Insufficient storage space is available.

## Example

**Initialising a message from a supplied buffer** .

: 
  ```
  void my_free (void *data, void *hint)
  {
      free (data);
  }
  
     /*  ...  */
  
  void *data = malloc (6);
  assert (data);
  memcpy (data, "ABCDEF", 6);
  zmq_msg_t msg;
  rc = zmq_msg_init_data (&msg, data, 6, my_free, NULL);
  assert (rc == 0);
  ```

## See Also

**[zmq_msg_init_size](https://linux.die.net/man/3/zmq_msg_init_size)** (3) **[zmq_msg_init](https://linux.die.net/man/3/zmq_msg_init)** (3) **[zmq_msg_close](https://linux.die.net/man/3/zmq_msg_close)** (3) **[zmq_msg_data](https://linux.die.net/man/3/zmq_msg_data)** (3) **[zmq_msg_size](https://linux.die.net/man/3/zmq_msg_size)** (3) **[zmq](https://linux.die.net/man/7/zmq)** (7)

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

**[zmq_cpp](https://linux.die.net/man/7/zmq_cpp)** (7), **[zmq_msg_copy](https://linux.die.net/man/3/zmq_msg_copy)** (3), **[zmq_msg_move](https://linux.die.net/man/3/zmq_msg_move)** (3)