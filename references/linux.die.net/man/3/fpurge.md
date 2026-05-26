---
title: "fpurge(3): purge stream - Linux man page"
source: "https://linux.die.net/man/3/fpurge"
---

# fpurge(3) - Linux man page

## Name

fpurge, __fpurge - purge a stream

## Synopsis

```
/* unsupported */
#include <stdio.h>
int fpurge(FILE *stream);
/* supported */
#include <stdio.h>
#include <stdio_ext.h>
void  __fpurge(FILE *stream);
```

## Description

The function **fpurge** () clears the buffers of the given stream. For output streams this discards any unwritten output. For input streams this discards any input read from the underlying object but not yet obtained via ***[getc](https://linux.die.net/man/3/getc)** (3)* ; this includes any text pushed back via ***[ungetc](https://linux.die.net/man/3/ungetc)** (3)* . See also ***[fflush](https://linux.die.net/man/3/fflush)** (3)* .

The function **__fpurge** () does precisely the same, but without returning a value.

## Return Value

Upon successful completion **fpurge** () returns 0. On error, it returns -1 and sets *errno* appropriately.

## Errors

**EBADF**
: *stream* is not an open stream.

## Conforming to

These functions are nonstandard and not portable. The function **fpurge** () was introduced in 4.4BSD and is not available under Linux. The function **__fpurge** () was introduced in Solaris, and is present in glibc 2.1.95 and later.

## Notes

Usually it is a mistake to want to discard input buffers.

## See Also

***[fflush](https://linux.die.net/man/3/fflush)** (3)* , ***[setbuf](https://linux.die.net/man/3/setbuf)** (3)* , ***[stdio_ext](https://linux.die.net/man/3/stdio_ext)** (3)*

## Referenced By

**[explain](https://linux.die.net/man/1/explain)** (1), **[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fpurge](https://linux.die.net/man/3/explain_fpurge)** (3), **[explain_fpurge_or_die](https://linux.die.net/man/3/explain_fpurge_or_die)** (3)