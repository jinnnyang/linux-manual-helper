---
title: explain_gettimeofday_or_die(3) - Linux man page
source: "https://linux.die.net/man/3/explain_gettimeofday_or_die"
---

# explain_gettimeofday_or_die(3) - Linux man page

## Name

explain_gettimeofday_or_die - get time and report errors

## Synopsis

#include <libexplain/gettimeofday.h>  
void explain_gettimeofday_or_die(struct timeval *tv, struct timezone *tz);

## Description

The **explain_gettimeofday_or_die** function is used to call the **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) system call. On failure an explanation will be printed to *stderr* , obtained from **[explain_gettimeofday](https://linux.die.net/man/3/explain_gettimeofday)** (3), and then the process terminates by calling exit(EXIT_FAILURE).

This function is intended to be used in a fashion similar to the following example:

: 
  ```
  explain_gettimeofday_or_die(tv, tz);
  ```

*tv*

The tv, exactly as to be passed to the **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) system call.

*tz*

The tz, exactly as to be passed to the **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) system call.
Returns:
: This function only returns on success. On failure, prints an explanation and exits.

## See Also

**[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2)

: get time

**[explain_gettimeofday](https://linux.die.net/man/3/explain_gettimeofday)** (3)
: explain **[gettimeofday](https://linux.die.net/man/2/gettimeofday)** (2) errors

**[exit](https://linux.die.net/man/2/exit)** (2)

terminate the calling process

## Copyright

libexplain version 0.52  
Copyright © 2008 Peter Miller

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3)