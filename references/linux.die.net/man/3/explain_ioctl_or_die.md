---
title: explain_ioctl_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_ioctl_or_die"
---

# explain_ioctl_or_die(3) - Linux man page

## Name

explain_ioctl_or_die - control device and report errors

## Synopsis

#include <libexplain/ioctl.h>  
int explain_ioctl_or_die(int fildes, int request, void *data);

## Description

The **explain_ioctl_or_die** function is used to call the **[ioctl](https://linux.die.net/man/2/ioctl)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_ioctl](https://linux.die.net/man/3/explain_ioctl)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  int result = explain_ioctl_or_die(fildes, request, data);
  ```

*fildes*

The fildes, exactly as to be passed to the **[ioctl](https://linux.die.net/man/2/ioctl)** (2) system call.

*request*

The request, exactly as to be passed to the **[ioctl](https://linux.die.net/man/2/ioctl)** (2) system call.

*data*

The data, exactly as to be passed to the **[ioctl](https://linux.die.net/man/2/ioctl)** (2) system call.
Returns:
: This function only returns on success, see **[ioctl](https://linux.die.net/man/2/ioctl)** (2) for more information. On failure, prints an explanation and exit()s.

## See Also

**[ioctl](https://linux.die.net/man/2/ioctl)** (2)

: control device

**[explain_ioctl](https://linux.die.net/man/3/explain_ioctl)** (3)
: explain **[ioctl](https://linux.die.net/man/2/ioctl)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)