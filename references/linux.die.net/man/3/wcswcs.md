---
title: "wcswcs(3): find wide substring - Linux man page"
source: "https://linux.die.net/man/3/wcswcs"
---

# wcswcs(3) - Linux man page

## Prolog

This manual page is part of the POSIX Programmer's Manual. The Linux implementation of this interface may differ (consult the corresponding Linux manual page for details of Linux behavior), or the interface may not be implemented on Linux.

## Name

wcswcs - find a wide substring ( **LEGACY** )

## Synopsis

**#include <[wchar.h](https://linux.die.net/include/wchar.h)>  
**

wchar_t *wcswcs(const wchar_t * *ws1* **, const wchar_t *** *ws2* **);  
**

## Description

The *wcswcs* () function shall locate the first occurrence in the wide-character string pointed to by *ws1* of the sequence of wide-character codes (excluding the terminating null wide-character code) in the wide-character string pointed to by *ws2* .

## Return Value

Upon successful completion, *wcswcs* () shall return a pointer to the located wide-character string or a null pointer if the wide-character string is not found.

If *ws2* points to a wide-character string with zero length, the function shall return *ws1* .

## Errors

No errors are defined.

*The following sections are informative.*

## Examples

None.

## Application Usage

This function was not included in the final ISO/IEC 9899:1990/Amendment 1:1995 (E). Application developers are strongly encouraged to use the *wcsstr* () function instead.

## Rationale

None.

## Future Directions

This function may be withdrawn in a future version.

## See Also

*wcschr* (), *wcsstr* (), the Base Definitions volume of IEEE Std 1003.1-2001, *<[wchar.h](https://linux.die.net/include/wchar.h)>*

## Copyright

Portions of this text are reprinted and reproduced in electronic form from IEEE Std 1003.1, 2003 Edition, Standard for Information Technology -- Portable Operating System Interface (POSIX), The Open Group Base Specifications Issue 6, Copyright © 2001-2003 by the Institute of Electrical and Electronics Engineers, Inc and The Open Group. In the event of any discrepancy between this version and the original IEEE and The Open Group Standard, the original IEEE and The Open Group Standard is the referee document. The original Standard can be obtained online at [http://www.opengroup.org/unix/online.html](http://www.opengroup.org/unix/online.html) .