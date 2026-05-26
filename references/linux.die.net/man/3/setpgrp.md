---
title: "setpgrp(3): set process group ID - Linux man page"
source: "https://linux.die.net/man/3/setpgrp"
---

# setpgrp(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

setpgrp - set the process group ID

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

pid_t setpgrp(void); **  
**

## Description

If the calling process is not already a session leader, *setpgrp* () sets the process group ID of the calling process to the process ID of the calling process. If *setpgrp* () creates a new session, then the new session has no controlling terminal.

The *setpgrp* () function has no effect when the calling process is a session leader.

## Return Value

Upon completion, *setpgrp* () shall return the process group ID.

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

*exec* (), *fork* (), *getpid* (), *getsid* (), *kill* (), *setpgid* (), *setsid* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .