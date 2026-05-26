---
title: ieee1284_set_timeout(3) - Linux man page
source: "https://linux.die.net/man/3/ieee1284_set_timeout"
---

# ieee1284_set_timeout(3) - Linux man page

## Name

ieee1284_set_timeout - modify inactivity timeout

## Synopsis

```
#include <ieee1284.h>
```

**struct timeval *ieee1284_set_timeout(struct parport *** *port* **, struct timeval *** *timeout* **);**

## Description

This function sets a new value for the inactivity timeout (used for block transfer functions), and returns the old value.

The *port* must be claimed.

The *timeout* parameter may be **NULL** , in which case the old value is left unchanged.

## Return Value

This function returns a pointer to a struct timeval representing the old value. This uses the same storage as the *port* structure, and so is not valid after closing the port.

## Notes

Note that this is an inactivity time-out, not an absolute time-out. During a data transfer, if the peripheral is inactive for the length of time specified then the host gives up.

It is also advisory; no guarantee is made that the transfer will ever complete.

## Author

**Tim Waugh** <[twaugh@redhat.com](mailto:twaugh@redhat.com)>

: Author.

## Copyright

Copyright © 2001-2003 Tim Waugh

## Referenced By

**[libieee1284](https://linux.die.net/man/3/libieee1284)** (3)