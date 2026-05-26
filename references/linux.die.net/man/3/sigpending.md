---
title: "sigpending(3): examine pending signals - Linux man page"
source: "https://linux.die.net/man/3/sigpending"
---

# sigpending(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

sigpending - examine pending signals

## Synopsis

**#include <[signal.h](https://linux.die.net/include/signal.h)>  
**

int sigpending(sigset_t * *set* **);  
**

## Description

The *sigpending* () function shall store, in the location referenced by the *set* argument, the set of signals that are blocked from delivery to the calling thread and that are pending on the process or the calling thread.

## Return Value

Upon successful completion, *sigpending* () shall return 0; otherwise, -1 shall be returned and *errno* set to indicate the error.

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

*sigaddset* (), *sigdelset* (), *sigemptyset* (), *sigfillset* (), *sigismember* (), *sigprocmask* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[signal.h](https://linux.die.net/include/signal.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .