---
title: explain_readlink_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_readlink_or_die"
---

# explain_readlink_or_die(3) - Linux man page

## Name

explain_readlink_or_die - read value of a symbolic link and report errors

## Synopsis

#include <libexplain/readlink.h>  
ssize_t explain_readlink_or_die(const char *pathname, char *data, size_t data_size);  
ssize_t explain_readlink_on_error(const char *pathname, char *data, size_t data_size))

## Description

The **explain_readlink_or_die** function is used to call the **[readlink](https://linux.die.net/man/2/readlink)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_readlink](https://linux.die.net/man/3/explain_readlink)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_readlink_on_error** function is used to call the **[readlink](https://linux.die.net/man/2/readlink)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_readlink](https://linux.die.net/man/3/explain_readlink)** (3) function, but still returns to the caller.

*pathname*
: The pathname, exactly as to be passed to the **[readlink](https://linux.die.net/man/2/readlink)** (2) system call.

*data*

The data, exactly as to be passed to the **[readlink](https://linux.die.net/man/2/readlink)** (2) system call.
*data_size*
: The data_size, exactly as to be passed to the **[readlink](https://linux.die.net/man/2/readlink)** (2) system call.

## Return Value

The **explain_readlink_or_die** function only returns on success, see **[readlink](https://linux.die.net/man/2/readlink)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_readlink_on_error** function always returns the value return by the wrapped **[readlink](https://linux.die.net/man/2/readlink)** (2) system call.

## Example

The **explain_readlink_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  ssize_t result = explain_readlink_or_die(pathname, data, data_size);
  ```

## See Also

**[readlink](https://linux.die.net/man/2/readlink)** (2)

: read value of a symbolic link

**[explain_readlink](https://linux.die.net/man/3/explain_readlink)** (3)
: explain **[readlink](https://linux.die.net/man/2/readlink)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2009 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)