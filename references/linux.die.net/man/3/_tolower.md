---
title: _tolower(3) - Linux man page
source: "https://linux.die.net/man/3/_tolower"
---

# _tolower(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

_tolower - transliterate uppercase characters to lowercase

## Synopsis

**#include <[ctype.h](https://linux.die.net/include/ctype.h)>  
**

int _tolower(int *c* **);  
**

## Description

The *_tolower* () macro shall be equivalent to *tolower* ( *c* ) except that the application shall ensure that the argument *c* is an uppercase letter.

## Return Value

Upon successful completion, *_tolower* () shall return the lowercase letter corresponding to the argument passed.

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

*tolower* (), *isupper* (), the Base Definitions volume of IEEE Std 1003.1-2001, Chapter 7, Locale, *<[ctype.h](https://linux.die.net/include/ctype.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .