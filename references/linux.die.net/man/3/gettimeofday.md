---
title: "gettimeofday(3): date/time - Linux man page"
source: "https://linux.die.net/man/3/gettimeofday"
---

# gettimeofday(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

gettimeofday - get the date and time

## Synopsis

**#include <[sys/time.h](https://linux.die.net/include/sys/time.h)>  
**

int gettimeofday(struct timeval *restrict *tp* **, void *restrict** *tzp* **);  
**

## Description

The *gettimeofday* () function shall obtain the current time, expressed as seconds and microseconds since the Epoch, and store it in the **timeval** structure pointed to by *tp* . The resolution of the system clock is unspecified.

If *tzp* is not a null pointer, the behavior is unspecified.

## Return Value

The *gettimeofday* () function shall return 0 and no value shall be reserved to indicate an error.

## Errors

No errors are defined.

*The following sections are informative.*

## Examples

None.

## Application Usage

None.

## Rationale

None.

## Future Directions

None.

## See Also

*ctime* (), *ftime* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/time.h](https://linux.die.net/include/sys/time.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .

## Referenced By

**[omping](https://linux.die.net/man/8/omping)** (8)