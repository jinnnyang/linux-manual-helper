---
title: "zmq_version(3): report 0MQ library version - Linux man page"
source: "https://linux.die.net/man/3/zmq_version"
---

# zmq_version(3) - Linux man page

## Name

zmq_version - report 0MQ library version

## Synopsis

**void zmq_version (int** **major* **, int** **minor* **, int** **patch* **);**

## Description

The *zmq_version()* function shall fill in the integer variables pointed to by the *major* , *minor* and *patch* arguments with the major, minor and patch level components of the 0MQ library version.

This functionality is intended for applications or language bindings dynamically linking to the 0MQ library that wish to determine the actual version of the 0MQ library they are using.

## Return Value

There is no return value.

## Errors

No errors are defined.

## Example

**Printing out the version of the 0MQ library** .

: 
  ```
  int major, minor, patch;
  zmq_version (&major, &minor, &patch);
  printf ("Current 0MQ version is %d.%d.%d\n", major, minor, patch);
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