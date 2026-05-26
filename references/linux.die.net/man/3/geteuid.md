---
title: "geteuid(3): effective user ID - Linux man page"
source: "https://linux.die.net/man/3/geteuid"
---

# geteuid(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

geteuid - get the effective user ID

## Synopsis

**#include <[unistd.h](https://linux.die.net/include/unistd.h)>  
**

uid_t geteuid(void);

## Description

The *geteuid* () function shall return the effective user ID of the calling process.

## Return Value

The *geteuid* () function shall always be successful and no return value is reserved to indicate an error.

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

*getegid* (), *getgid* (), *getuid* (), *setegid* (), *seteuid* (), *setgid* (), *setregid* (), *setreuid* (), *setuid* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[sys/types.h](https://linux.die.net/include/sys/types.h)>* , *<[unistd.h](https://linux.die.net/include/unistd.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .