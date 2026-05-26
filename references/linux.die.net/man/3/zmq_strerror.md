---
title: "zmq_strerror(3): 0MQ error message string - Linux man page"
source: "https://linux.die.net/man/3/zmq_strerror"
---

# zmq_strerror(3) - Linux man page

## Name

zmq_strerror - get 0MQ error message string

## Synopsis

**const char *zmq_strerror (int** *errnum* **);**

## Description

The *zmq_strerror()* function shall return a pointer to an error message string corresponding to the error number specified by the *errnum* argument. As 0MQ defines additional error numbers over and above those defined by the operating system, applications should use *zmq_strerror()* in preference to the standard *strerror()* function.

## Return Value

The *zmq_strerror()* function shall return a pointer to an error message string.

## Errors

No errors are defined.

## Example

**Displaying an error message when a 0MQ context cannot be initialised** .

: 
  ```
  void *ctx = zmq_init (1, 1, 0);
  if (!ctx) {
      printf ("Error occurred during zmq_init(): %s\n", zmq_strerror (errno));
      abort ();
  }
  ```

## See Also

**[zmq](https://linux.die.net/man/7/zmq)** (7)

## Authors

This 0MQ manual page was written by Martin Sustrik < **[sustrik@250bpm.com](mailto:sustrik@250bpm.com)** [1] > and Martin Lucina < **[mato@kotelna.sk](mailto:mato@kotelna.sk)** [2] >.

## Notes

1.

[sustrik@250bpm.com](mailto:sustrik@250bpm.com)
: [mailto:sustrik@250bpm.com](mailto:sustrik@250bpm.com)

2.

[mato@kotelna.sk](mailto:mato@kotelna.sk)
: [mailto:mato@kotelna.sk](mailto:mato@kotelna.sk)