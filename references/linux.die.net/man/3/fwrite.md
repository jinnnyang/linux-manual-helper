---
title: "fwrite(3): binary stream input/output - Linux man page"
source: "https://linux.die.net/man/3/fwrite"
---

# fwrite(3) - Linux man page

## Name

fread, fwrite - binary stream input/output

## Synopsis

```
#include <stdio.h>
size_t fread(void *ptr, size_t size, size_t nmembFILE *" stream );

size_t fwrite(const void *ptr, size_t size, size_t nmemb,
FILE *stream);
```

## Description

The function **fread** () reads *nmemb* elements of data, each *size* bytes long, from the stream pointed to by *stream* , storing them at the location given by *ptr* .

The function **fwrite** () writes *nmemb* elements of data, each *size* bytes long, to the stream pointed to by *stream* , obtaining them from the location given by *ptr* .

For nonlocking counterparts, see ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)* .

## Return Value

On success, **fread** () and **fwrite** () return the number of *items* read or written. This number equals the number of bytes transferred only when *size* is 1. If an error occurs, or the end of the file is reached, the return value is a short item count (or zero).

**fread** () does not distinguish between end-of-file and error, and callers must use ***[feof](https://linux.die.net/man/3/feof)** (3)* and ***[ferror](https://linux.die.net/man/3/ferror)** (3)* to determine which occurred.

## Conforming to

C89, POSIX.1-2001.

## See Also

***[read](https://linux.die.net/man/2/read)** (2)* , ***[write](https://linux.die.net/man/2/write)** (2)* , ***[feof](https://linux.die.net/man/3/feof)** (3)* , ***[ferror](https://linux.die.net/man/3/ferror)** (3)* , ***[unlocked_stdio](https://linux.die.net/man/3/unlocked_stdio)** (3)*

## Referenced By

**[explain](https://linux.die.net/man/3/explain)** (3), **[explain_fwrite](https://linux.die.net/man/3/explain_fwrite)** (3), **[explain_fwrite_or_die](https://linux.die.net/man/3/explain_fwrite_or_die)** (3), **[libraptor](https://linux.die.net/man/3/libraptor)** (3), **[putc](https://linux.die.net/man/3/putc)** (3), **[putw](https://linux.die.net/man/3/putw)** (3)