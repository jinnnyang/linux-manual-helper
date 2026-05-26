---
title: pack_fgets(3) - Linux man page
source: "https://linux.die.net/man/3/pack_fgets"
---

# pack_fgets(3) - Linux man page

## Name

pack_fgets - Reads a line from the stream. Allegro game programming library.

## Synopsis

**#include <allegro.h>**

**char *pack_fgets(char *p, int max, PACKFILE *f);**

## Description

Reads a line from the stream 'f', storing it at location pointed to by 'p'. Stops when a linefeed is encountered, or 'max' bytes have been read. The end of line is handled by detecting the right combination of characters for the platform. This supports CR-LF (DOS/Windows), LF (Unix), and CR (Mac) formats. However, the trailing carriage return is not included in the returned string, in order to provide easy code portability across platforms. If you need the carriage return, use pack_fread() and/or pack_getc() instead. Example:

```
char buf[256];
...
while (pack_fgets(buf, sizeof(buf), input_file)) {
   /* Process input line. */
}
fclose(input_file);
```

## Return Value

Returns the pointer 'p' on success, or NULL on error.

## See Also

***[pack_fopen](https://linux.die.net/man/3/pack_fopen)** (3)* , ***[pack_fopen_chunk](https://linux.die.net/man/3/pack_fopen_chunk)** (3)* , ***[pack_fread](https://linux.die.net/man/3/pack_fread)** (3)* , ***[pack_getc](https://linux.die.net/man/3/pack_getc)** (3)*