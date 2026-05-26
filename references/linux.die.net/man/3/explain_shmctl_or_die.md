---
title: explain_shmctl_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_shmctl_or_die"
---

# explain_shmctl_or_die(3) - Linux man page

## Name

explain_shmctl_or_die - shared memory control and report errors

## Synopsis

#include <libexplain/shmctl.h>  
void explain_shmctl_or_die(int shmid, int command, struct shmid_ds *data);  
int explain_shmctl_on_error(int shmid, int command, struct shmid_ds *data);

## Description

The **explain_shmctl_or_die** function is used to call the **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_shmctl](https://linux.die.net/man/3/explain_shmctl)** (3) function, and then the process terminates by calling exit(EXIT_FAILURE).

The **explain_shmctl_on_error** function is used to call the **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from the **[explain_shmctl](https://linux.die.net/man/3/explain_shmctl)** (3) function, but still returns to the caller.

*shmid*

The shmid, exactly as to be passed to the **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call.

*command*

The command, exactly as to be passed to the **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call.

*data*

The data, exactly as to be passed to the **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call.

## Return Value

The **explain_shmctl_or_die** function only returns on success, see **[shmctl](https://linux.die.net/man/2/shmctl)** (2) for more information. On failure, prints an explanation and exits, it does not return.

The **explain_shmctl_on_error** function always returns the value return by the wrapped **[shmctl](https://linux.die.net/man/2/shmctl)** (2) system call.

## Example

The **explain_shmctl_or_die** function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_shmctl_or_die(shmid, command, data);
  ```

## See Also

**[shmctl](https://linux.die.net/man/2/shmctl)** (2)

: shared memory control

**[explain_shmctl](https://linux.die.net/man/3/explain_shmctl)** (3)
: explain **[shmctl](https://linux.die.net/man/2/shmctl)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2011 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)