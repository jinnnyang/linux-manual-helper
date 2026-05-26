---
title: "timer_delete(3): delete per-process timer - Linux man page"
source: "https://linux.die.net/man/3/timer_delete"
---

# timer_delete(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

timer_delete - delete a per-process timer ( **REALTIME** )

## Synopsis

**#include <[time.h](https://linux.die.net/include/time.h)>  
**

int timer_delete(timer_t *timerid* **);  
**

## Description

The *timer_delete* () function deletes the specified timer, *timerid* , previously created by the *timer_create* () function. If the timer is armed when *timer_delete* () is called, the behavior shall be as if the timer is automatically disarmed before removal. The disposition of pending signals for the deleted timer is unspecified.

## Return Value

If successful, the *timer_delete* () function shall return a value of zero. Otherwise, the function shall return a value of -1 and set *errno* to indicate the error.

## Errors

The *timer_delete* () function shall fail if:

**EINVAL**
: The timer ID specified by *timerid* is not a valid timer ID.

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

*timer_create* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[time.h](https://linux.die.net/include/time.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .